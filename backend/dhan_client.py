import asyncio
import websockets
import json
import logging
from typing import Dict, Any, Callable, List, Set
from config import settings

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class DhanWebSocketClient:
    """Client for Dhan WebSocket real-time data"""
    
    # Dhan WebSocket URL
    WS_URL_BASE = "wss://api-feed.dhan.co"
    
    def __init__(self):
        self.access_token = settings.dhan_access_token
        self.client_id = settings.dhan_client_id
        self.ws = None
        self.subscribed_instruments: Set[str] = set()
        self.callbacks: List[Callable] = []
        self.running = False
        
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
dhan_client = DhanWebSocketClient()

