import React, { useState } from 'react';
import './OptionRow.css';

function OptionRow({ 
  strike, 
  isATM, 
  callSymbol, 
  putSymbol, 
  callLTP, 
  putLTP, 
  onPlaceOrder,
  isLoggedIn 
}) {
  const [callLots, setCallLots] = useState(1);
  const [putLots, setPutLots] = useState(1);
  
  // NIFTY lot size is 75
  const LOT_SIZE = 75;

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

