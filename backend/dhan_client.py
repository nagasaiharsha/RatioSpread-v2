import asyncio
import websockets
import json
import logging
from typing import Dict, Any, Callable, List, Set, Optional
from dhanhq import dhanhq
from config import settings
from instrument_master import instrument_master

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class DhanClient:
    """Client for Dhan API - handles both REST API (orders) and WebSocket (market data)"""
    
    # Dhan WebSocket URL
    WS_URL_BASE = "wss://api-feed.dhan.co"
    
    def __init__(self):
        self.access_token = settings.dhan_access_token
        self.client_id = settings.dhan_client_id
        
        # Initialize Dhan REST API client
        self.dhan = dhanhq(self.client_id, self.access_token)
        
        # WebSocket related attributes
        self.ws = None
        self.subscribed_instruments: Set[str] = set()
        self.callbacks: List[Callable] = []
        self.running = False
    
    # ==================== ORDER MANAGEMENT METHODS ====================
    
    def convert_symbol_to_security_id(self, symbol: str) -> str:
        """
        Convert trading symbol to Dhan security ID
        
        For now, this is a placeholder that returns the symbol as-is.
        In production, you should:
        1. Download Dhan's instrument master CSV
        2. Parse and cache it
        3. Look up security IDs by symbol
        
        Dhan instrument master: https://images.dhan.co/api-data/api-scrip-master.csv
        """
        # TODO: Implement proper symbol to security ID mapping
        logger.warning(f"Symbol '{symbol}' needs to be converted to Dhan security ID")
        logger.warning("Please use numeric security IDs from Dhan's instrument master file")
        return symbol
    
    def place_order(
        self,
        exchange: str,
        tradingsymbol: str,
        transaction_type: str,  # BUY or SELL
        quantity: int,
        price: float = 0,
        product: str = "INTRADAY",
        order_type: str = "MARKET",
        validity: str = "DAY",
        remarks: str = ""
    ) -> Dict[str, Any]:
        """
        Place an order via Dhan API
        
        Args:
            exchange: Exchange segment (NSE, BSE, NFO, etc.)
            tradingsymbol: Trading symbol
            transaction_type: BUY or SELL
            quantity: Order quantity
            price: Order price (0 for market orders)
            product: Product type (INTRADAY, CNC, MARGIN)
            order_type: Order type (MARKET, LIMIT, STOP_LOSS, etc.)
            validity: Order validity (DAY, IOC)
            remarks: Order remarks/tag
        
        Returns:
            Dict with order response
        """
        try:
            # Map parameters to Dhan format
            # Use string constants as per Dhan API
            dhan_transaction_type = "BUY" if transaction_type.upper() in ["B", "BUY"] else "SELL"
            
            # Map exchange
            exchange_map = {
                "NSE": "NSE_EQ",
                "BSE": "BSE_EQ",
                "NFO": "NSE_FNO",
                "BFO": "BSE_FNO",
                "MCX": "MCX_COMM"
            }
            dhan_exchange = exchange_map.get(exchange.upper(), "NSE_FNO")
            
            # Map product type
            product_map = {
                "INTRADAY": "INTRADAY",
                "MIS": "INTRADAY",
                "CNC": "CNC",
                "NRML": "MARGIN",
                "MARGIN": "MARGIN"
            }
            dhan_product = product_map.get(product.upper(), "INTRADAY")
            
            # Map order type
            order_type_map = {
                "MARKET": "MARKET",
                "MKT": "MARKET",
                "LIMIT": "LIMIT",
                "LMT": "LIMIT",
                "STOP_LOSS": "STOP_LOSS",
                "SL-MKT": "STOP_LOSS",
                "STOP_LOSS_LIMIT": "STOP_LOSS_MARKET",
                "SL-LMT": "STOP_LOSS_MARKET"
            }
            dhan_order_type = order_type_map.get(order_type.upper(), "MARKET")
            
            # Map validity
            validity_map = {
                "DAY": "DAY",
                "IOC": "IOC"
            }
            dhan_validity = validity_map.get(validity.upper(), "DAY")
            
            # Convert symbol to security ID
            # Note: Dhan requires numeric security IDs, not symbol strings
            security_id = tradingsymbol
            
            # Check if it's already a numeric ID
            try:
                int(security_id)
                logger.info(f"Using numeric security_id: {security_id}")
            except ValueError:
                # It's a symbol string - try to convert using instrument master
                logger.info(f"Converting symbol '{tradingsymbol}' to security_id...")
                security_id = instrument_master.get_security_id(tradingsymbol)
                
                if security_id is None:
                    logger.error(f"Could not find security_id for symbol: '{tradingsymbol}'")
                    
                    # Try to find similar instruments
                    suggestions = instrument_master.search_instruments(tradingsymbol.split()[0] if ' ' in tradingsymbol else tradingsymbol[:5], limit=5)
                    
                    error_msg = f"Symbol '{tradingsymbol}' not found in Dhan instrument master.\n\n"
                    
                    if suggestions:
                        error_msg += "Similar instruments found:\n"
                        for sug in suggestions:
                            error_msg += f"- {sug['symbol']} (ID: {sug['security_id']})\n"
                        error_msg += "\nPlease use the correct symbol format or security ID."
                    else:
                        error_msg += "No similar instruments found. Please check the symbol format."
                    
                    return {
                        "stat": "Not_Ok",
                        "emsg": error_msg
                    }
                
                logger.info(f"Converted '{tradingsymbol}' -> security_id: {security_id}")
            
            # Place the order
            response = self.dhan.place_order(
                security_id=security_id,
                exchange_segment=dhan_exchange,
                transaction_type=dhan_transaction_type,
                quantity=quantity,
                order_type=dhan_order_type,
                product_type=dhan_product,
                price=price if price > 0 else 0,
                validity=dhan_validity,
                tag=remarks
            )
            
            logger.info(f"Dhan order response: {response}")
            
            # Normalize response to match Shoonya format for compatibility
            if response.get("status") == "success":
                return {
                    "stat": "Ok",
                    "norenordno": response.get("data", {}).get("orderId", ""),
                    "dhan_response": response
                }
            else:
                return {
                    "stat": "Not_Ok",
                    "emsg": response.get("remarks", "Order placement failed"),
                    "dhan_response": response
                }
                
        except Exception as e:
            logger.error(f"Error placing order: {e}")
            return {
                "stat": "Not_Ok",
                "emsg": str(e)
            }
    
    def get_order_book(self) -> Dict[str, Any]:
        """Get order book from Dhan"""
        try:
            response = self.dhan.get_order_list()
            logger.info(f"Dhan order book response: {response}")
            
            # Normalize response
            if response.get("status") == "success":
                return {
                    "stat": "Ok",
                    "data": response.get("data", []),
                    "dhan_response": response
                }
            else:
                return {
                    "stat": "Not_Ok",
                    "emsg": response.get("remarks", "Failed to fetch order book"),
                    "dhan_response": response
                }
                
        except Exception as e:
            logger.error(f"Error fetching order book: {e}")
            return {
                "stat": "Not_Ok",
                "emsg": str(e)
            }
    
    def get_positions(self) -> Dict[str, Any]:
        """Get current positions from Dhan"""
        try:
            response = self.dhan.get_positions()
            logger.info(f"Dhan positions response: {response}")
            
            # Normalize response
            if response.get("status") == "success":
                return {
                    "stat": "Ok",
                    "data": response.get("data", []),
                    "dhan_response": response
                }
            else:
                return {
                    "stat": "Not_Ok",
                    "emsg": response.get("remarks", "Failed to fetch positions"),
                    "dhan_response": response
                }
                
        except Exception as e:
            logger.error(f"Error fetching positions: {e}")
            return {
                "stat": "Not_Ok",
                "emsg": str(e)
            }
    
    def cancel_order(self, order_id: str) -> Dict[str, Any]:
        """Cancel an order"""
        try:
            response = self.dhan.cancel_order(order_id)
            logger.info(f"Dhan cancel order response: {response}")
            
            # Normalize response
            if response.get("status") == "success":
                return {
                    "stat": "Ok",
                    "dhan_response": response
                }
            else:
                return {
                    "stat": "Not_Ok",
                    "emsg": response.get("remarks", "Failed to cancel order"),
                    "dhan_response": response
                }
                
        except Exception as e:
            logger.error(f"Error canceling order: {e}")
            return {
                "stat": "Not_Ok",
                "emsg": str(e)
            }
    
    def modify_order(
        self,
        order_id: str,
        order_type: str = "MARKET",
        quantity: int = None,
        price: float = None,
        trigger_price: float = None,
        validity: str = "DAY"
    ) -> Dict[str, Any]:
        """Modify an existing order"""
        try:
            # Map order type
            order_type_map = {
                "MARKET": "MARKET",
                "MKT": "MARKET",
                "LIMIT": "LIMIT",
                "LMT": "LIMIT",
                "STOP_LOSS": "STOP_LOSS",
                "SL-MKT": "STOP_LOSS",
            }
            dhan_order_type = order_type_map.get(order_type.upper(), "MARKET")
            
            # Map validity
            validity_map = {
                "DAY": "DAY",
                "IOC": "IOC"
            }
            dhan_validity = validity_map.get(validity.upper(), "DAY")
            
            response = self.dhan.modify_order(
                order_id=order_id,
                order_type=dhan_order_type,
                leg_name="ENTRY_LEG",
                quantity=quantity,
                price=price if price else 0,
                trigger_price=trigger_price if trigger_price else 0,
                validity=dhan_validity
            )
            
            logger.info(f"Dhan modify order response: {response}")
            
            # Normalize response
            if response.get("status") == "success":
                return {
                    "stat": "Ok",
                    "dhan_response": response
                }
            else:
                return {
                    "stat": "Not_Ok",
                    "emsg": response.get("remarks", "Failed to modify order"),
                    "dhan_response": response
                }
                
        except Exception as e:
            logger.error(f"Error modifying order: {e}")
            return {
                "stat": "Not_Ok",
                "emsg": str(e)
            }
    
    # ==================== WEBSOCKET METHODS ====================
        
    async def connect(self):
        """Connect to Dhan WebSocket"""
        try:
            # Construct the full URL with auth parameters
            full_ws_url = f"{self.WS_URL_BASE}?version=2&token={self.access_token}&clientId={self.client_id}&authType=2"
            
            self.ws = await websockets.connect(full_ws_url)
            
            logger.info("Connected to Dhan WebSocket")
            self.running = True
            
        except Exception as e:
            logger.error(f"Failed to connect to Dhan WebSocket: {e}")
            raise
    
    async def subscribe(self, instruments: List[Dict[str, Any]]):
        """
        Subscribe to instruments
        
        Args:
            instruments: List of dicts with keys:
                - ExchangeSegment: 2 for NSE_FNO
                - SecurityId: Instrument token/security ID
        """
        if not self.ws:
            logger.error("WebSocket not connected")
            return
        
        try:
            subscribe_message = {
                "RequestCode": 15,  # Subscribe to ticker data
                "InstrumentCount": len(instruments),
                "InstrumentList": instruments
            }
            
            await self.ws.send(json.dumps(subscribe_message))
            
            for instrument in instruments:
                security_id = instrument.get("SecurityId")
                self.subscribed_instruments.add(str(security_id))
            
            logger.info(f"Subscribed to {len(instruments)} instruments")
            
        except Exception as e:
            logger.error(f"Failed to subscribe: {e}")
    
    async def unsubscribe(self, instruments: List[Dict[str, Any]]):
        """Unsubscribe from instruments"""
        if not self.ws:
            return
        
        try:
            unsubscribe_message = {
                "RequestCode": 16,  # Unsubscribe
                "InstrumentCount": len(instruments),
                "InstrumentList": instruments
            }
            
            await self.ws.send(json.dumps(unsubscribe_message))
            
            for instrument in instruments:
                security_id = instrument.get("SecurityId")
                self.subscribed_instruments.discard(str(security_id))
            
            logger.info(f"Unsubscribed from {len(instruments)} instruments")
            
        except Exception as e:
            logger.error(f"Failed to unsubscribe: {e}")
    
    def add_callback(self, callback: Callable):
        """Add a callback function to handle incoming data"""
        self.callbacks.append(callback)
    
    async def receive_data(self):
        """Receive and process data from WebSocket"""
        try:
            while self.running and self.ws:
                message = await self.ws.recv()
                data = json.loads(message)
                
                # Process the data
                if data.get("Type") == "Ticker":
                    # Call all registered callbacks
                    for callback in self.callbacks:
                        try:
                            if asyncio.iscoroutinefunction(callback):
                                await callback(data)
                            else:
                                callback(data)
                        except Exception as e:
                            logger.error(f"Callback error: {e}")
                
        except websockets.exceptions.ConnectionClosed:
            logger.warning("WebSocket connection closed")
            self.running = False
        except Exception as e:
            logger.error(f"Error receiving data: {e}")
            self.running = False
    
    async def disconnect(self):
        """Disconnect from WebSocket"""
        self.running = False
        if self.ws:
            await self.ws.close()
            logger.info("Disconnected from Dhan WebSocket")
    
    async def run(self):
        """Main run loop"""
        await self.connect()
        await self.receive_data()


# Global instance
dhan_client = DhanClient()

