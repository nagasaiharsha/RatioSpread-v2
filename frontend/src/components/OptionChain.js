import React, { useState, useEffect } from 'react';
import './OptionChain.css';
import OptionRow from './OptionRow';
import axios from 'axios';

const API_URL = 'http://localhost:8000';

function OptionChain({ marketData, onPlaceOrder, subscribeToInstruments, isLoggedIn }) {
  const [spotPrice, setSpotPrice] = useState(24000);
  const [symbol, setSymbol] = useState('NIFTY');
  const [expiry, setExpiry] = useState('26DEC25');  // Updated to current expiry
  const [strikes, setStrikes] = useState([]);
  const [spreadRatio, setSpreadRatio] = useState(5);  // Default spread ratio
  const [securityIdMap, setSecurityIdMap] = useState({});  // Maps display symbols to security IDs
  const [isLoadingSecurityIds, setIsLoadingSecurityIds] = useState(false);

  const generateStrikes = async (spot) => {
    const atmStrike = Math.round(spot / 50) * 50; // Round to nearest 50
    const strikeList = [];
    
    // Generate 6 strikes below ATM (OTM Puts / ITM Calls)
    for (let i = 6; i >= 1; i--) {
      strikeList.push(atmStrike - (i * 50));
    }
    
    // Add ATM
    strikeList.push(atmStrike);
    
    // Generate 6 strikes above ATM (ITM Puts / OTM Calls)
    for (let i = 1; i <= 6; i++) {
      strikeList.push(atmStrike + (i * 50));
    }
    
    setStrikes(strikeList);
    
    // Fetch real security IDs from backend
    try {
      setIsLoadingSecurityIds(true);
      const strikesParam = strikeList.join(',');
      const response = await axios.get(`${API_URL}/api/option-chain-security-ids`, {
        params: {
          symbol: symbol,
          expiry: expiry,
          strikes: strikesParam
        }
      });
      
      if (response.data.status === 'success') {
        const secIdMap = response.data.data;
        setSecurityIdMap(secIdMap);
        
        // Subscribe to instruments using real security IDs
        const instruments = Object.entries(secIdMap || {}).map(([displaySymbol, securityId]) => ({
          ExchangeSegment: 2,  // NSE_FNO
          SecurityId: securityId
        }));
        
        if (instruments.length > 0) {
          subscribeToInstruments(instruments);
        } else {
          console.warn('No security IDs found for the given strikes. Check if instrument master is loaded.');
        }
      }
    } catch (error) {
      console.error('Failed to fetch security IDs:', error);
      console.error('Will not be able to receive market data without valid security IDs');
    } finally {
      setIsLoadingSecurityIds(false);
    }
  };

  // Generate strikes based on spot price, symbol, or expiry changes
  useEffect(() => {
    generateStrikes(spotPrice);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [spotPrice, symbol, expiry]);

  const handleSpotPriceChange = (e) => {
    const value = parseFloat(e.target.value);
    if (!isNaN(value)) {
      setSpotPrice(value);
    }
  };

  const getATMStrike = () => {
    return Math.round(spotPrice / 50) * 50;
  };

  return (
    <div className="option-chain-container">
      <div className="controls-panel">
        <div className="control-group">
          <label>Symbol:</label>
          <input 
            type="text" 
            value={symbol}
            onChange={(e) => setSymbol(e.target.value.toUpperCase())}
            className="control-input"
          />
        </div>
        
        <div className="control-group">
          <label>Expiry:</label>
          <input 
            type="text" 
            value={expiry}
            onChange={(e) => setExpiry(e.target.value.toUpperCase())}
            className="control-input"
            placeholder="26DEC25"
          />
        </div>
        
        <div className="control-group">
          <label>Spot Price:</label>
          <input 
            type="number" 
            value={spotPrice}
            onChange={handleSpotPriceChange}
            className="control-input"
            step="0.5"
          />
        </div>
        
        <div className="control-group">
          <label>ATM Strike:</label>
          <div className="atm-display">{getATMStrike()}</div>
        </div>
        
        <div className="control-group">
          <label>Spread Ratio:</label>
          <input 
            type="number" 
            value={spreadRatio}
            onChange={(e) => setSpreadRatio(parseInt(e.target.value) || 5)}
            className="control-input"
            min="1"
            step="1"
          />
        </div>

        {isLoadingSecurityIds && (
          <div className="control-group">
            <label>Status:</label>
            <div className="loading-indicator">Loading instruments...</div>
          </div>
        )}
      </div>

      <div className="option-chain-table">
        <div className="table-header">
          <div className="call-side-header">
            <h3>📈 CALL OPTIONS</h3>
          </div>
          <div className="strike-header">
            <h3>STRIKE</h3>
          </div>
          <div className="put-side-header">
            <h3>📉 PUT OPTIONS</h3>
          </div>
        </div>

        <div className="table-subheader">
          <div className="call-side-subheader">
            <span className="col-lots">Lots</span>
            <span className="col-ltp">LTP</span>
            <span className="col-premium">Premium</span>
            <span className="col-actions">Action</span>
          </div>
          <div className="strike-subheader">
            <span>Price</span>
          </div>
          <div className="put-side-subheader">
            <span className="col-actions">Action</span>
            <span className="col-premium">Premium</span>
            <span className="col-ltp">LTP</span>
            <span className="col-lots">Lots</span>
          </div>
        </div>

        <div className="table-body">
          {strikes.map((strike) => {
            const isATM = strike === getATMStrike();
            const callSymbol = `${symbol}${expiry}${strike}CE`;
            const putSymbol = `${symbol}${expiry}${strike}PE`;
            
            // Get market data for this strike
            const callData = marketData[`${strike}CE`] || { ltp: 0 };
            const putData = marketData[`${strike}PE`] || { ltp: 0 };
            
            // Get ATM data for combined premium calculation
            const atmStrike = getATMStrike();
            const atmCallData = marketData[`${atmStrike}CE`] || { ltp: 0 };
            const atmPutData = marketData[`${atmStrike}PE`] || { ltp: 0 };
            
            return (
              <OptionRow
                key={strike}
                strike={strike}
                isATM={isATM}
                callSymbol={callSymbol}
                putSymbol={putSymbol}
                callLTP={callData.ltp}
                putLTP={putData.ltp}
                atmCallLTP={atmCallData.ltp}
                atmPutLTP={atmPutData.ltp}
                atmStrike={atmStrike}
                spreadRatio={spreadRatio}
                onPlaceOrder={onPlaceOrder}
                isLoggedIn={isLoggedIn}
              />
            );
          })}
        </div>
      </div>
    </div>
  );
}

export default OptionChain;

