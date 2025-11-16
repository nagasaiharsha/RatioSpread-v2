from pydantic import BaseModel, Field
from typing import Optional, Literal


class LoginRequest(BaseModel):
    """Login request model"""
    pass  # Uses credentials from config


class OrderRequest(BaseModel):
    """Order placement request model"""
    exchange: str = Field(default="NFO", description="Exchange (NFO for options)")
    tradingsymbol: str = Field(..., description="Trading symbol (e.g., NIFTY24NOV21000CE)")
    transaction_type: Literal["B", "S"] = Field(..., description="B for Buy, S for Sell")
    quantity: int = Field(..., gt=0, description="Number of lots")
    price: float = Field(default=0, description="Price (0 for market order)")
    product: str = Field(default="NRML", description="Product type")
    order_type: str = Field(default="MKT", description="Order type (MKT/LMT)")
    retention: str = Field(default="DAY", description="Order retention")
    remarks: str = Field(default="", description="Order remarks")


class OrderResponse(BaseModel):
    """Order response model"""
    status: str
    message: str
    order_id: Optional[str] = None


class PositionResponse(BaseModel):
    """Position response model"""
    status: str
    data: Optional[dict] = None


class SubscriptionRequest(BaseModel):
    """WebSocket subscription request"""
    instruments: list[dict] = Field(..., description="List of instruments to subscribe")
    
    class Config:
        json_schema_extra = {
            "example": {
                "instruments": [
                    {
                        "ExchangeSegment": 2,
                        "SecurityId": "52175"
                    }
                ]
            }
        }


class OptionChainRequest(BaseModel):
    """Option chain request"""
    symbol: str = Field(default="NIFTY", description="Underlying symbol")
    expiry: str = Field(..., description="Expiry date (DDMMMYY format, e.g., 24NOV24)")
    spot_price: Optional[float] = Field(None, description="Current spot price")
    
    class Config:
        json_schema_extra = {
            "example": {
                "symbol": "NIFTY",
                "expiry": "24NOV24",
                "spot_price": 21000
            }
        }


class MarketDataUpdate(BaseModel):
    """Market data update from WebSocket"""
    security_id: str
    ltp: float
    volume: Optional[int] = None
    oi: Optional[int] = None
    timestamp: Optional[str] = None

