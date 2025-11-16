import React from 'react';
import './Header.css';

function Header({ isLoggedIn, onLogin }) {
  return (
    <header className="header">
      <div className="header-content">
        <div className="header-left">
          <h1 className="header-title">📊 Option Trading System</h1>
          <p className="header-subtitle">Ratio Spread Strategy Platform</p>
        </div>
        
        <div className="header-right">
          {!isLoggedIn ? (
            <button className="login-button" onClick={onLogin}>
              🔐 Login to Shoonya
            </button>
          ) : (
            <div className="login-status">
              <span className="status-indicator connected"></span>
              <span>Logged In</span>
            </div>
          )}
        </div>
      </div>
    </header>
  );
}

export default Header;

