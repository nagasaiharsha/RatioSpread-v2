import asyncio
import json
import logging
from fastapi import FastAPI, WebSocket, WebSocketDisconnect, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from typing import List, Dict, Any
import uvicorn
from contextlib import asynccontextmanager

from config import settings
from models import (
    LoginRequest, OrderRequest, OrderResponse,
    PositionResponse, SubscriptionRequest, OptionChainRequest
)
from shoonya_client import shoonya_client
from dhan_client import dhan_client
from instrument_master import instrument_master

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Manage startup and shutdown events"""
    logger.info("Starting up application...")
    
    # Add callback for Dhan data
    dhan_client.add_callback(handle_dhan_data)
    
    # Start Dhan WebSocket in background
    asyncio.create_task(start_dhan_websocket())
    
    yield
    
    logger.info("Shutting down application...")
    await dhan_client.disconnect()


app = FastAPI(title="Option Trading System", version="1.0.0", lifespan=lifespan)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify your frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Store active WebSocket connections
active_connections: List[WebSocket] = []

# Store latest market data
market_data_cache: Dict[str, Dict[str, Any]] = {}

# Store security ID to display symbol mapping (e.g., "52175" -> "23700CE")
security_id_to_display: Dict[str, str] = {}


class ConnectionManager:
    """Manage WebSocket connections"""
    
    def __init__(self):
        self.active_connections: List[WebSocket] = []
    
    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)
        logger.info(f"Client connected. Total connections: {len(self.active_connections)}")
    
    def disconnect(self, websocket: WebSocket):
        self.active_connections.remove(websocket)
        logger.info(f"Client disconnected. Total connections: {len(self.active_connections)}")
    
    async def broadcast(self, message: dict):
        """Broadcast message to all connected clients"""
        disconnected = []
        for connection in self.active_connections:
            try:
                await connection.send_json(message)
            except Exception as e:
                logger.error(f"Error sending to client: {e}")
                disconnected.append(connection)
        
        # Remove disconnected clients
        for conn in disconnected:
            if conn in self.active_connections:
                self.active_connections.remove(conn)


manager = ConnectionManager()


async def handle_dhan_data(data: Dict[str, Any]):
    """Handle incoming data from Dhan WebSocket"""
    try:
        # Extract relevant data
        security_id = str(data.get("SecurityId", ""))
        ltp = data.get("LTP", 0)
        
        # Get display symbol (e.g., "23700CE") if mapped
        display_symbol = security_id_to_display.get(security_id, security_id)
        
        market_data = {
            "security_id": security_id,
            "display_symbol": display_symbol,
            "ltp": ltp,
            "volume": data.get("Volume", 0),
            "oi": data.get("OpenInterest", 0),
            "timestamp": data.get("Timestamp", "")
        }
        
        # Update cache with both keys for flexibility
        market_data_cache[security_id] = market_data
        market_data_cache[display_symbol] = market_data
        
        # Broadcast to all connected frontend clients
        await manager.broadcast({
            "type": "market_data",
            "data": market_data
        })
        
    except Exception as e:
        logger.error(f"Error handling Dhan data: {e}")


async def start_dhan_websocket():
    """Start Dhan WebSocket connection"""
    try:
        logger.info("Starting Dhan WebSocket...")
        await dhan_client.run()
    except Exception as e:
        logger.error(f"Dhan WebSocket error: {e}")
        # Retry after delay
        await asyncio.sleep(5)
        asyncio.create_task(start_dhan_websocket())


@app.get("/")
async def root():
    return {
        "message": "Option Trading System API",
        "version": "1.0.0",
        "status": "running"
    }


@app.post("/api/login")
async def login():
    """Login - For Dhan, authentication is done via access token (no login required)"""
    try:
        # Dhan uses access token authentication, no separate login needed
        # Just verify that the credentials are configured
        if not settings.dhan_access_token or not settings.dhan_client_id:
            raise HTTPException(
                status_code=401,
                detail="Dhan credentials not configured. Please check DHAN_CLIENT_ID and DHAN_ACCESS_TOKEN in .env file"
            )
        
        return {
            "status": "success",
            "message": "Dhan authentication ready (token-based)",
            "client_id": settings.dhan_client_id
        }
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Login check error: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/order", response_model=OrderResponse)
async def place_order(order: OrderRequest):
    """Place an order via Dhan API"""
    try:
        response = dhan_client.place_order(
            exchange=order.exchange,
            tradingsymbol=order.tradingsymbol,
            transaction_type=order.transaction_type,
            quantity=order.quantity,
            price=order.price,
            product=order.product,
            order_type=order.order_type,
            validity=order.retention,  # Dhan uses 'validity' instead of 'retention'
            remarks=order.remarks
        )
        
        if response.get("stat") == "Ok":
            return OrderResponse(
                status="success",
                message="Order placed successfully via Dhan",
                order_id=response.get("norenordno")
            )
        else:
            raise HTTPException(
                status_code=400,
                detail=response.get("emsg", "Order placement failed")
            )
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Order placement error: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/positions")
async def get_positions():
    """Get current positions from Dhan"""
    try:
        response = dhan_client.get_positions()
        
        if response.get("stat") == "Ok":
            return {
                "status": "success",
                "data": response.get("data", [])
            }
        else:
            raise HTTPException(
                status_code=400,
                detail=response.get("emsg", "Failed to fetch positions")
            )
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Get positions error: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/orderbook")
async def get_orderbook():
    """Get order book from Dhan"""
    try:
        response = dhan_client.get_order_book()
        
        if response.get("stat") == "Ok":
            return {
                "status": "success",
                "data": response.get("data", [])
            }
        else:
            raise HTTPException(
                status_code=400,
                detail=response.get("emsg", "Failed to fetch order book")
            )
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Get order book error: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/subscribe")
async def subscribe_instruments(request: SubscriptionRequest):
    """Subscribe to instruments for real-time data"""
    try:
        await dhan_client.subscribe(request.instruments)
        return {
            "status": "success",
            "message": f"Subscribed to {len(request.instruments)} instruments"
        }
    except Exception as e:
        logger.error(f"Subscription error: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    """WebSocket endpoint for real-time market data to frontend"""
    await manager.connect(websocket)
    
    try:
        while True:
            # Receive messages from client (e.g., subscription requests)
            data = await websocket.receive_text()
            message = json.loads(data)
            
            if message.get("type") == "subscribe":
                instruments = message.get("instruments", [])
                await dhan_client.subscribe(instruments)
                await websocket.send_json({
                    "type": "subscription_ack",
                    "message": f"Subscribed to {len(instruments)} instruments"
                })
            
            elif message.get("type") == "ping":
                await websocket.send_json({"type": "pong"})
                
    except WebSocketDisconnect:
        manager.disconnect(websocket)
        logger.info("Client disconnected")
    except Exception as e:
        logger.error(f"WebSocket error: {e}")
        manager.disconnect(websocket)


@app.get("/api/market-data")
async def get_market_data():
    """Get cached market data"""
    return {
        "status": "success",
        "data": market_data_cache
    }


@app.get("/api/option-chain-security-ids")
async def get_option_chain_security_ids(symbol: str, expiry: str, strikes: str):
    """
    Get security IDs for an option chain
    
    Args:
        symbol: Base symbol (e.g., "NIFTY")
        expiry: Expiry date (e.g., "26DEC25" or "26-Dec-2024")
        strikes: Comma-separated strike prices (e.g., "23700,23750,23800")
    
    Returns:
        Mapping of display symbols (e.g., "23700CE") to security IDs
    """
    try:
        # Parse strikes from comma-separated string
        strike_list = [int(s.strip()) for s in strikes.split(',')]
        
        # Get security IDs from instrument master
        security_id_map = instrument_master.get_option_chain_security_ids(
            symbol=symbol,
            expiry=expiry,
            strikes=strike_list
        )
        
        # Also update the global reverse mapping for data broadcasting
        global security_id_to_display
        for display_symbol, security_id in security_id_map.items():
            security_id_to_display[security_id] = display_symbol
        
        logger.info(f"Mapped {len(security_id_map)} option contracts for {symbol} {expiry}")
        
        return {
            "status": "success",
            "data": security_id_map,
            "count": len(security_id_map)
        }
    except Exception as e:
        logger.error(f"Get option chain security IDs error: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/search-instruments")
async def search_instruments(keyword: str, limit: int = 20):
    """Search for instruments by keyword"""
    try:
        results = instrument_master.search_instruments(keyword, limit)
        return {
            "status": "success",
            "data": results
        }
    except Exception as e:
        logger.error(f"Search instruments error: {e}")
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host=settings.backend_host,
        port=settings.backend_port,
        reload=True
    )

