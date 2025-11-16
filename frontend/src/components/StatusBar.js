import React from 'react';
import './StatusBar.css';

function StatusBar({ isConnected, isLoggedIn }) {
  return (
    <div className="status-bar">
      <div className="status-item">
        <span className={`status-dot ${isConnected ? 'connected' : 'disconnected'}`}></span>
        <span>WebSocket: {isConnected ? 'Connected' : 'Disconnected'}</span>
      </div>
      
      <div className="status-item">
        <span className={`status-dot ${isLoggedIn ? 'connected' : 'disconnected'}`}></span>
        <span>Dhan: {isLoggedIn ? 'Connected' : 'Not Connected'}</span>
      </div>
      
      <div className="status-item">
        <span className="status-label">Data Source:</span>
        <span className="status-value">Dhan WebSocket</span>
      </div>
      
      <div className="status-item">
        <span className="status-label">Order Execution:</span>
        <span className="status-value">Dhan API</span>
      </div>
    </div>
  );
}

export default StatusBar;

