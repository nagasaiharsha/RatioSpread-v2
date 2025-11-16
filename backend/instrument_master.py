"""
Dhan Instrument Master Manager

This module handles downloading, parsing, and caching Dhan's instrument master data.
It provides symbol-to-security-ID mapping for order placement.
"""

import requests
import pandas as pd
import logging
from typing import Dict, Optional
from datetime import datetime, timedelta
import os

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class InstrumentMaster:
    """Manages Dhan instrument master data"""
    
    INSTRUMENT_MASTER_URL = "https://images.dhan.co/api-data/api-scrip-master.csv"
    CACHE_FILE = "dhan_instruments_cache.csv"
    CACHE_EXPIRY_HOURS = 24  # Refresh daily
    
    def __init__(self):
        self.instruments_df: Optional[pd.DataFrame] = None
        self.symbol_map: Dict[str, str] = {}  # symbol -> security_id
        self.last_updated: Optional[datetime] = None
        
    def is_cache_valid(self) -> bool:
        """Check if cached data is still valid"""
        if not os.path.exists(self.CACHE_FILE):
            return False
            
        if self.last_updated is None:
            return False
            
        expiry_time = self.last_updated + timedelta(hours=self.CACHE_EXPIRY_HOURS)
        return datetime.now() < expiry_time
    
    def download_instrument_master(self) -> bool:
        """Download instrument master from Dhan"""
        try:
            logger.info(f"Downloading instrument master from {self.INSTRUMENT_MASTER_URL}")
            response = requests.get(self.INSTRUMENT_MASTER_URL, timeout=30)
            response.raise_for_status()
            
            # Save to cache file
            with open(self.CACHE_FILE, 'wb') as f:
                f.write(response.content)
            
            logger.info(f"Instrument master downloaded successfully")
            return True
            
        except Exception as e:
            logger.error(f"Failed to download instrument master: {e}")
            return False
    
    def load_instruments(self) -> bool:
        """Load and parse instrument master data"""
        try:
            # Check if we need to download fresh data
            if not self.is_cache_valid():
                if not self.download_instrument_master():
                    if not os.path.exists(self.CACHE_FILE):
                        logger.error("No cached instrument data available")
                        return False
                    logger.warning("Using stale cached data")
            
            # Load CSV
            logger.info("Loading instrument master data...")
            self.instruments_df = pd.read_csv(self.CACHE_FILE)
            
            # Build symbol map for NFO (Options & Futures)
            self._build_symbol_map()
            
            self.last_updated = datetime.now()
            logger.info(f"Loaded {len(self.symbol_map)} instruments")
            return True
            
        except Exception as e:
            logger.error(f"Failed to load instrument master: {e}")
            return False
    
    def _build_symbol_map(self):
        """Build mapping from trading symbols to security IDs"""
        if self.instruments_df is None:
            return
        
        self.symbol_map.clear()
        
        # Filter for options and futures (NSE exchange with option types or futures)
        nfo_df = self.instruments_df[
            (self.instruments_df['SEM_EXM_EXCH_ID'] == 'NSE') &
            ((self.instruments_df['SEM_OPTION_TYPE'].isin(['CE', 'PE'])) |
             (self.instruments_df['SEM_INSTRUMENT_NAME'].str.contains('FUT', na=False)))
        ].copy()
        
        for _, row in nfo_df.iterrows():
            try:
                security_id = str(row['SEM_SMST_SECURITY_ID'])
                trading_symbol = str(row['SEM_TRADING_SYMBOL']).strip()
                
                # Create multiple mappings for flexibility
                # 1. Original trading symbol
                self.symbol_map[trading_symbol] = security_id
                
                # 2. Without spaces (e.g., "NIFTY28NOV2421000CE")
                clean_symbol = trading_symbol.replace(' ', '').replace('-', '')
                self.symbol_map[clean_symbol] = security_id
                
                # 3. Uppercase version
                self.symbol_map[trading_symbol.upper()] = security_id
                self.symbol_map[clean_symbol.upper()] = security_id
                
            except Exception as e:
                logger.debug(f"Skipping row due to error: {e}")
                continue
    
    def _parse_frontend_symbol(self, symbol: str) -> Optional[str]:
        """
        Convert frontend symbol format to Dhan format
        
        Frontend: NIFTY28NOV2421000CE
        Dhan:     NIFTY-Nov2024-21000-CE
        """
        import re
        
        # Try to match pattern: SYMBOL + DDMMMYY + STRIKE + CE/PE
        # Example: NIFTY28NOV2421000CE
        pattern = r'^([A-Z]+)(\d{2})([A-Z]{3})(\d{2})(\d+)(CE|PE)$'
        match = re.match(pattern, symbol.upper())
        
        if not match:
            return None
        
        base_symbol, day, month_short, year_short, strike, option_type = match.groups()
        
        # Convert month abbreviation
        month_map = {
            'JAN': 'Jan', 'FEB': 'Feb', 'MAR': 'Mar', 'APR': 'Apr',
            'MAY': 'May', 'JUN': 'Jun', 'JUL': 'Jul', 'AUG': 'Aug',
            'SEP': 'Sep', 'OCT': 'Oct', 'NOV': 'Nov', 'DEC': 'Dec'
        }
        
        month_full = month_map.get(month_short.upper())
        if not month_full:
            return None
        
        # Convert year (24 -> 2024)
        year_full = f"20{year_short}"
        
        # Build Dhan format: SYMBOL-MmmYYYY-STRIKE-CE/PE
        dhan_symbol = f"{base_symbol}-{month_full}{year_full}-{strike}-{option_type}"
        
        return dhan_symbol
    
    def get_security_id(self, symbol: str) -> Optional[str]:
        """
        Get security ID for a given trading symbol
        
        Args:
            symbol: Trading symbol (e.g., "NIFTY28NOV2421000CE" or "NIFTY-Nov2024-21000-CE")
        
        Returns:
            Security ID as string, or None if not found
        """
        # Ensure instruments are loaded
        if not self.symbol_map:
            if not self.load_instruments():
                return None
        
        # Try direct lookup first
        if symbol in self.symbol_map:
            return self.symbol_map[symbol]
        
        # Try converting frontend format to Dhan format
        dhan_format = self._parse_frontend_symbol(symbol)
        if dhan_format:
            logger.info(f"Converted '{symbol}' -> '{dhan_format}'")
            if dhan_format in self.symbol_map:
                return self.symbol_map[dhan_format]
        
        # Try various other formats
        variations = [
            symbol.upper(),
            symbol.replace(' ', '').replace('-', ''),
            symbol.replace(' ', '').replace('-', '').upper()
        ]
        
        for variation in variations:
            if variation in self.symbol_map:
                return self.symbol_map[variation]
        
        return None
    
    def search_instruments(self, keyword: str, limit: int = 10) -> list:
        """
        Search for instruments by keyword
        
        Args:
            keyword: Search keyword
            limit: Maximum results to return
        
        Returns:
            List of matching instruments with security_id and symbol
        """
        if self.instruments_df is None:
            if not self.load_instruments():
                return []
        
        # Filter options and futures matching keyword
        nfo_df = self.instruments_df[
            (self.instruments_df['SEM_EXM_EXCH_ID'] == 'NSE') &
            ((self.instruments_df['SEM_OPTION_TYPE'].isin(['CE', 'PE'])) |
             (self.instruments_df['SEM_INSTRUMENT_NAME'].str.contains('FUT', na=False)))
        ]
        
        matches = nfo_df[
            nfo_df['SEM_TRADING_SYMBOL'].str.contains(keyword, case=False, na=False)
        ].head(limit)
        
        results = []
        for _, row in matches.iterrows():
            results.append({
                'security_id': str(row['SEM_SMST_SECURITY_ID']),
                'symbol': str(row['SEM_TRADING_SYMBOL']),
                'instrument_name': str(row.get('SEM_INSTRUMENT_NAME', '')),
                'expiry_date': str(row.get('SEM_EXPIRY_DATE', ''))
            })
        
        return results
    
    def get_option_chain_security_ids(self, symbol: str, expiry: str, strikes: list) -> Dict[str, str]:
        """
        Get security IDs for an entire option chain
        
        Args:
            symbol: Base symbol (e.g., "NIFTY")
            expiry: Expiry date format (e.g., "28NOV24" or "28-Nov-2024")
            strikes: List of strike prices
        
        Returns:
            Dict mapping "21000CE", "21000PE" etc to security IDs
        """
        result = {}
        
        for strike in strikes:
            for option_type in ['CE', 'PE']:
                # Try multiple date formats
                date_formats = [
                    expiry,  # As provided
                    expiry.upper(),
                    expiry.replace('-', '').upper()
                ]
                
                for date_fmt in date_formats:
                    # Try different symbol formats
                    symbol_variations = [
                        f"{symbol}{date_fmt}{strike}{option_type}",
                        f"{symbol} {date_fmt} {strike} {option_type}",
                        f"{symbol} {expiry} {strike} {option_type}"
                    ]
                    
                    for sym_var in symbol_variations:
                        sec_id = self.get_security_id(sym_var)
                        if sec_id:
                            result[f"{strike}{option_type}"] = sec_id
                            break
                    
                    if f"{strike}{option_type}" in result:
                        break
        
        return result


# Global instance
instrument_master = InstrumentMaster()


# Initialize on import
def initialize():
    """Initialize instrument master on module import"""
    try:
        logger.info("Initializing instrument master...")
        if instrument_master.load_instruments():
            logger.info("Instrument master initialized successfully")
        else:
            logger.warning("Failed to initialize instrument master - will retry on first use")
    except Exception as e:
        logger.error(f"Error initializing instrument master: {e}")


# Auto-initialize
initialize()

