import React, { useState } from 'react';
import './OptionRow.css';

function OptionRow({ 
  strike, 
  isATM, 
  callSymbol, 
  putSymbol, 
  callLTP, 
  putLTP,
  atmCallLTP,
  atmPutLTP,
  atmStrike,
  onPlaceOrder,
  isLoggedIn 
}) {
  const [callLots, setCallLots] = useState(1);
  const [putLots, setPutLots] = useState(1);
  const [callSpreadRatio, setCallSpreadRatio] = useState(5);  // Individual ratio for call
  const [putSpreadRatio, setPutSpreadRatio] = useState(5);    // Individual ratio for put
  
  // NIFTY lot size is 75
  const LOT_SIZE = 75;
  
  // Calculate combined premium: ATM_LTP - (SpreadRatio * OTM_LTP)
  const callCombinedPremium = isATM ? 0 : (atmCallLTP - (callSpreadRatio * callLTP));
  const putCombinedPremium = isATM ? 0 : (atmPutLTP - (putSpreadRatio * putLTP));

  const handleBuyCall = () => {
    if (!isLoggedIn) {
      alert('Please login first!');
      return;
    }
    
    const orderData = {
      exchange: 'NFO',
      tradingsymbol: callSymbol,
      transaction_type: 'B',
      quantity: callLots * LOT_SIZE,  // Convert lots to quantity
      price: 0,
      product: 'NRML',
      order_type: 'MKT'
    };
    
    onPlaceOrder(orderData);
  };

  const handleSellCall = () => {
    if (!isLoggedIn) {
      alert('Please login first!');
      return;
    }
    
    const orderData = {
      exchange: 'NFO',
      tradingsymbol: callSymbol,
      transaction_type: 'S',
      quantity: callLots * LOT_SIZE,  // Convert lots to quantity
      price: 0,
      product: 'NRML',
      order_type: 'MKT'
    };
    
    onPlaceOrder(orderData);
  };

  const handleBuyPut = () => {
    if (!isLoggedIn) {
      alert('Please login first!');
      return;
    }
    
    const orderData = {
      exchange: 'NFO',
      tradingsymbol: putSymbol,
      transaction_type: 'B',
      quantity: putLots * LOT_SIZE,  // Convert lots to quantity
      price: 0,
      product: 'NRML',
      order_type: 'MKT'
    };
    
    onPlaceOrder(orderData);
  };

  const handleSellPut = () => {
    if (!isLoggedIn) {
      alert('Please login first!');
      return;
    }
    
    const orderData = {
      exchange: 'NFO',
      tradingsymbol: putSymbol,
      transaction_type: 'S',
      quantity: putLots * LOT_SIZE,  // Convert lots to quantity
      price: 0,
      product: 'NRML',
      order_type: 'MKT'
    };
    
    onPlaceOrder(orderData);
  };

  // Spread Ratio Entry for CALL: Buy 1 lot ATM, Sell spreadRatio lots OTM
  const handleSpreadRatioCall = () => {
    if (!isLoggedIn) {
      alert('Please login first!');
      return;
    }
    
    if (isATM) {
      alert('SR-E is not available for ATM strike. Use OTM strikes.');
      return;
    }
    
    // Get ATM symbol using the passed atmStrike prop
    const atmCallSymbol = callSymbol.replace(`${strike}CE`, `${atmStrike}CE`);
    
    // Buy ATM
    const buyATMOrder = {
      exchange: 'NFO',
      tradingsymbol: atmCallSymbol,
      transaction_type: 'B',
      quantity: callLots * LOT_SIZE,
      price: 0,
      product: 'NRML',
      order_type: 'MKT'
    };
    
    // Sell OTM (callSpreadRatio times)
    const sellOTMOrder = {
      exchange: 'NFO',
      tradingsymbol: callSymbol,
      transaction_type: 'S',
      quantity: callLots * callSpreadRatio * LOT_SIZE,
      price: 0,
      product: 'NRML',
      order_type: 'MKT'
    };
    
    // Place both orders
    onPlaceOrder(buyATMOrder);
    setTimeout(() => onPlaceOrder(sellOTMOrder), 500);  // Small delay between orders
  };

  // Spread Ratio Entry for PUT: Buy 1 lot ATM, Sell spreadRatio lots OTM
  const handleSpreadRatioPut = () => {
    if (!isLoggedIn) {
      alert('Please login first!');
      return;
    }
    
    if (isATM) {
      alert('SR-E is not available for ATM strike. Use OTM strikes.');
      return;
    }
    
    // Get ATM symbol using the passed atmStrike prop
    const atmPutSymbol = putSymbol.replace(`${strike}PE`, `${atmStrike}PE`);
    
    // Buy ATM
    const buyATMOrder = {
      exchange: 'NFO',
      tradingsymbol: atmPutSymbol,
      transaction_type: 'B',
      quantity: putLots * LOT_SIZE,
      price: 0,
      product: 'NRML',
      order_type: 'MKT'
    };
    
    // Sell OTM (putSpreadRatio times)
    const sellOTMOrder = {
      exchange: 'NFO',
      tradingsymbol: putSymbol,
      transaction_type: 'S',
      quantity: putLots * putSpreadRatio * LOT_SIZE,
      price: 0,
      product: 'NRML',
      order_type: 'MKT'
    };
    
    // Place both orders
    onPlaceOrder(buyATMOrder);
    setTimeout(() => onPlaceOrder(sellOTMOrder), 500);  // Small delay between orders
  };

  return (
    <div className={`option-row ${isATM ? 'atm-row' : ''}`}>
      {/* Call Side */}
      <div className="call-side">
        <div className="lots-input-container">
          <input 
            type="number" 
            min="1" 
            value={callLots}
            onChange={(e) => setCallLots(parseInt(e.target.value) || 1)}
            className="lots-input"
          />
        </div>
        
        <div className={`ltp-display ${callLTP > 0 ? 'active' : ''}`}>
          {callLTP > 0 ? callLTP.toFixed(2) : '--'}
        </div>
        
        <div className={`premium-display ${!isATM && callCombinedPremium !== 0 ? 'active' : ''}`}>
          {!isATM && callCombinedPremium !== 0 ? callCombinedPremium.toFixed(2) : '--'}
        </div>
        
        <div className="ratio-input-container">
          <input 
            type="number" 
            min="1" 
            value={callSpreadRatio}
            onChange={(e) => setCallSpreadRatio(parseInt(e.target.value) || 5)}
            className="ratio-input"
          />
        </div>
        
        <div className="action-buttons">
          <button 
            className="buy-button"
            onClick={handleBuyCall}
            disabled={!isLoggedIn}
          >
            B
          </button>
          <button 
            className="sell-button"
            onClick={handleSellCall}
            disabled={!isLoggedIn}
          >
            S
          </button>
          {!isATM && (
            <button 
              className="spread-button"
              onClick={handleSpreadRatioCall}
              disabled={!isLoggedIn}
              title={`Buy ${callLots} lot ATM, Sell ${callLots * callSpreadRatio} lots OTM`}
            >
              SR-E
            </button>
          )}
        </div>
      </div>

      {/* Strike Price */}
      <div className={`strike-price ${isATM ? 'atm-strike' : ''}`}>
        {strike}
        {isATM && <span className="atm-badge">ATM</span>}
      </div>

      {/* Put Side */}
      <div className="put-side">
        <div className="action-buttons">
          {!isATM && (
            <button 
              className="spread-button"
              onClick={handleSpreadRatioPut}
              disabled={!isLoggedIn}
              title={`Buy ${putLots} lot ATM, Sell ${putLots * putSpreadRatio} lots OTM`}
            >
              SR-E
            </button>
          )}
          <button 
            className="buy-button"
            onClick={handleBuyPut}
            disabled={!isLoggedIn}
          >
            B
          </button>
          <button 
            className="sell-button"
            onClick={handleSellPut}
            disabled={!isLoggedIn}
          >
            S
          </button>
        </div>
        
        <div className="ratio-input-container">
          <input 
            type="number" 
            min="1" 
            value={putSpreadRatio}
            onChange={(e) => setPutSpreadRatio(parseInt(e.target.value) || 5)}
            className="ratio-input"
          />
        </div>
        
        <div className={`premium-display ${!isATM && putCombinedPremium !== 0 ? 'active' : ''}`}>
          {!isATM && putCombinedPremium !== 0 ? putCombinedPremium.toFixed(2) : '--'}
        </div>
        
        <div className={`ltp-display ${putLTP > 0 ? 'active' : ''}`}>
          {putLTP > 0 ? putLTP.toFixed(2) : '--'}
        </div>
        
        <div className="lots-input-container">
          <input 
            type="number" 
            min="1" 
            value={putLots}
            onChange={(e) => setPutLots(parseInt(e.target.value) || 1)}
            className="lots-input"
          />
        </div>
      </div>
    </div>
  );
}

export default OptionRow;

