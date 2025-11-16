import React, { useState, useEffect } from 'react';
import './OptionChain.css';
import OptionRow from './OptionRow';

function OptionChain({ marketData, onPlaceOrder, subscribeToInstruments, isLoggedIn }) {
  const [spotPrice, setSpotPrice] = useState(24000);
  const [symbol, setSymbol] = useState('NIFTY');
  const [expiry, setExpiry] = useState('26DEC25');  // Updated to current expiry
  const [strikes, setStrikes] = useState([]);
  const [spreadRatio, setSpreadRatio] = useState(5);  // Default spread ratio

  // Generate strikes based on spot price
  useEffect(() => {
    generateStrikes(spotPrice);
  }, [spotPrice]);

  const generateStrikes = (spot) => {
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
    
    // Subscribe to these instruments
    // Note: You'll need to map strikes to actual security IDs from Dhan
    // This is a placeholder - in production, you'd fetch instrument tokens
    const instruments = strikeList.flatMap(strike => [
      { ExchangeSegment: 2, SecurityId: `${strike}CE` }, // Call
      { ExchangeSegment: 2, SecurityId: `${strike}PE` }  // Put
    ]);
    
    subscribeToInstruments(instruments);
  };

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

