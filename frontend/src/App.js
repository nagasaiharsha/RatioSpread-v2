import React, { useState, useEffect, useCallback } from 'react';
import './App.css';
import OptionChain from './components/OptionChain';
import Header from './components/Header';
import StatusBar from './components/StatusBar';
import axios from 'axios';

const API_URL = 'http://localhost:8000';
const WS_URL = 'ws://localhost:8000/ws';

function App() {
  const [wsConnection, setWsConnection] = useState(null);
  const [isConnected, setIsConnected] = useState(false);
  const [isLoggedIn, setIsLoggedIn] = useState(false);
  const [marketData, setMarketData] = useState({});
  const [positions, setPositions] = useState([]);
  const [orders, setOrders] = useState([]);

  // Connect to WebSocket
  useEffect(() => {
    const connectWebSocket = () => {
      const ws = new WebSocket(WS_URL);

      ws.onopen = () => {
        console.log('WebSocket connected');
        setIsConnected(true);
        setWsConnection(ws);
      };

      ws.onmessage = (event) => {
        const message = JSON.parse(event.data);
        
        if (message.type === 'market_data') {
          setMarketData(prev => ({
            ...prev,
            [message.data.security_id]: message.data
          }));
        }
      };

      ws.onerror = (error) => {
        console.error('WebSocket error:', error);
      };

      ws.onclose = () => {
        console.log('WebSocket disconnected');
        setIsConnected(false);
        setWsConnection(null);
        
        // Reconnect after 3 seconds
        setTimeout(connectWebSocket, 3000);
      };

      return ws;
    };

    const ws = connectWebSocket();

    return () => {
      if (ws && ws.readyState === WebSocket.OPEN) {
        ws.close();
      }
    };
  }, []);

  // Login to Shoonya
  const handleLogin = async () => {
    try {
      const response = await axios.post(`${API_URL}/api/login`);
      if (response.data.status === 'success') {
        setIsLoggedIn(true);
        alert('Login successful!');
      }
    } catch (error) {
      console.error('Login failed:', error);
      alert('Login failed: ' + (error.response?.data?.detail || error.message));
    }
  };

  // Subscribe to instruments
  const subscribeToInstruments = useCallback((instruments) => {
    if (wsConnection && wsConnection.readyState === WebSocket.OPEN) {
      wsConnection.send(JSON.stringify({
        type: 'subscribe',
        instruments: instruments
      }));
    }
  }, [wsConnection]);

  // Place order
  const handlePlaceOrder = async (orderData) => {
    try {
      const response = await axios.post(`${API_URL}/api/order`, orderData);
      if (response.data.status === 'success') {
        alert(`Order placed successfully! Order ID: ${response.data.order_id}`);
        fetchOrderBook();
        fetchPositions();
      }
    } catch (error) {
      console.error('Order placement failed:', error);
      alert('Order failed: ' + (error.response?.data?.detail || error.message));
    }
  };

  // Fetch positions
  const fetchPositions = async () => {
    try {
      const response = await axios.get(`${API_URL}/api/positions`);
      if (response.data.status === 'success') {
        setPositions(response.data.data || []);
      }
    } catch (error) {
      console.error('Failed to fetch positions:', error);
    }
  };

  // Fetch order book
  const fetchOrderBook = async () => {
    try {
      const response = await axios.get(`${API_URL}/api/orderbook`);
      if (response.data.status === 'success') {
        setOrders(response.data.data || []);
      }
    } catch (error) {
      console.error('Failed to fetch order book:', error);
    }
  };

  return (
    <div className="App">
      <Header 
        isLoggedIn={isLoggedIn}
        onLogin={handleLogin}
      />
      
      <StatusBar 
        isConnected={isConnected}
        isLoggedIn={isLoggedIn}
      />
      
      <main className="main-content">
        <OptionChain 
          marketData={marketData}
          onPlaceOrder={handlePlaceOrder}
          subscribeToInstruments={subscribeToInstruments}
          isLoggedIn={isLoggedIn}
        />
      </main>
    </div>
  );
}

export default App;

