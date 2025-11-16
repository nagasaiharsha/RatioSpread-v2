# Configuration Guide

## Overview

This document explains all configuration options for the Option Trading System.

## Environment Variables

### Shoonya API Configuration

```bash
# User ID provided by Shoonya
SHOONYA_USER_ID=your_user_id

# Your account password (will be hashed before sending)
SHOONYA_PASSWORD=your_password

# Vendor code provided by Shoonya
SHOONYA_VENDOR_CODE=your_vendor_code

# API key from Shoonya developer portal
SHOONYA_API_KEY=your_api_key

# IMEI or unique device identifier
SHOONYA_IMEI=your_imei
```

#### Getting Shoonya Credentials:
1. Sign up at [Shoonya](https://shoonya.com/)
2. Go to Developer Portal
3. Generate API credentials
4. Note down all required fields

### Dhan API Configuration

```bash
# Client ID from Dhan
DHAN_CLIENT_ID=your_client_id

# Access token for API authentication
DHAN_ACCESS_TOKEN=your_access_token
```

#### Getting Dhan Credentials:
1. Sign up at [Dhan](https://dhan.co/)
2. Go to API Settings
3. Generate access token
4. Note down Client ID and Access Token

### Trading Configuration

```bash
# Exchange segment for options trading
DEFAULT_EXCHANGE=NFO

# Product type for orders
# Options: NRML (Normal), MIS (Intraday), CNC (Cash and Carry)
DEFAULT_PRODUCT=NRML
```

### Server Configuration

```bash
# Backend server host (0.0.0.0 for all interfaces)
BACKEND_HOST=0.0.0.0

# Backend server port
BACKEND_PORT=8000
```

## Frontend Configuration

### API Endpoints

Edit `frontend/src/App.js`:

```javascript
// For local development
const API_URL = 'http://localhost:8000';
const WS_URL = 'ws://localhost:8000/ws';

// For production
const API_URL = 'https://api.yourdomain.com';
const WS_URL = 'wss://api.yourdomain.com/ws';
```

### Option Chain Settings

Edit `frontend/src/components/OptionChain.js`:

```javascript
// Default symbol
const [symbol, setSymbol] = useState('NIFTY');

// Default expiry (DDMMMYY format)
const [expiry, setExpiry] = useState('28NOV24');

// Default spot price
const [spotPrice, setSpotPrice] = useState(21000);
```

## Trading Parameters

### Strike Generation

The system generates strikes based on spot price:
- **ATM (At The Money)**: Rounded to nearest 50
- **OTM Puts**: 6 strikes below ATM (50 point intervals)
- **OTM Calls**: 6 strikes above ATM (50 point intervals)
- **Total**: 13 strikes (6 below + ATM + 6 above)

To modify strike intervals, edit `frontend/src/components/OptionChain.js`:

```javascript
const generateStrikes = (spot) => {
  const atmStrike = Math.round(spot / 50) * 50; // Change 50 to your interval
  const strikeList = [];
  
  // Generate strikes below ATM
  for (let i = 6; i >= 1; i--) {
    strikeList.push(atmStrike - (i * 50)); // Change 50 to your interval
  }
  
  // Add ATM
  strikeList.push(atmStrike);
  
  // Generate strikes above ATM
  for (let i = 1; i <= 6; i++) {
    strikeList.push(atmStrike + (i * 50)); // Change 50 to your interval
  }
  
  return strikeList;
};
```

### Order Parameters

Default order settings in `backend/shoonya_client.py`:

```python
def place_order(
    self,
    exchange: str,           # NFO for options
    tradingsymbol: str,      # Option symbol (e.g., NIFTY24NOV21000CE)
    transaction_type: str,   # B for Buy, S for Sell
    quantity: int,           # Number of lots
    price: float = 0,        # 0 for market order
    product: str = "NRML",   # Product type
    order_type: str = "MKT", # Order type
    retention: str = "DAY",  # Order validity
    remarks: str = ""        # Optional remarks
)
```

## Instrument Mapping

### Dhan Security IDs

You need to map option symbols to Dhan security IDs. Example:

```javascript
// In frontend/src/components/OptionChain.js
const getSecurityId = (symbol, expiry, strike, optionType) => {
  // This is a placeholder
  // In production, fetch from Dhan API or maintain a mapping
  return `${strike}${optionType}`; // CE or PE
};
```

**Important**: For production, you should:
1. Fetch instrument list from Dhan API
2. Create a mapping of symbol+expiry+strike → SecurityId
3. Use actual SecurityIds for subscriptions

### Symbol Format

Shoonya trading symbols follow this format:
```
SYMBOL + EXPIRY + STRIKE + OPTION_TYPE

Examples:
- NIFTY24NOV21000CE (NIFTY Call at 21000 expiring 28-Nov-2024)
- NIFTY24NOV21000PE (NIFTY Put at 21000 expiring 28-Nov-2024)
- BANKNIFTY24NOV45000CE (Bank NIFTY Call)
```

## Lot Sizes

Configure lot sizes based on instrument:

```javascript
// In frontend/src/components/OptionRow.js
const getLotSize = (symbol) => {
  const lotSizes = {
    'NIFTY': 50,      // NIFTY lot size is 50
    'BANKNIFTY': 15,  // Bank NIFTY lot size is 15
    'FINNIFTY': 40,   // Fin NIFTY lot size is 40
  };
  
  return lotSizes[symbol] || 1;
};

// Then multiply by lot size when placing order
const quantity = lots * getLotSize(symbol);
```

## WebSocket Configuration

### Dhan WebSocket

```python
# In backend/dhan_client.py
WS_URL = "wss://api-feed.dhan.co"

# Exchange segments
NSE_EQ = 1   # NSE Equity
NSE_FNO = 2  # NSE F&O (Options)
MCX = 3      # MCX Commodity
CDS = 4      # Currency
```

### Subscription Format

```python
subscribe_message = {
    "RequestCode": 15,  # Subscribe to ticker
    "InstrumentCount": 1,
    "InstrumentList": [
        {
            "ExchangeSegment": 2,      # NSE F&O
            "SecurityId": "52175"      # Instrument token
        }
    ]
}
```

## Logging Configuration

### Backend Logging

Edit `backend/main.py`:

```python
import logging

# Set logging level
logging.basicConfig(
    level=logging.INFO,  # Change to DEBUG for verbose logs
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
```

Logging levels:
- `DEBUG`: Detailed information for debugging
- `INFO`: General information
- `WARNING`: Warning messages
- `ERROR`: Error messages
- `CRITICAL`: Critical errors

## Performance Tuning

### WebSocket Buffer Size

```python
# In backend/dhan_client.py
self.ws = await websockets.connect(
    self.WS_URL,
    max_size=10485760,  # 10MB buffer
    ping_interval=20,
    ping_timeout=20
)
```

### Connection Pool

For high-frequency trading, consider connection pooling:

```python
# In backend/shoonya_client.py
import aiohttp

async with aiohttp.ClientSession() as session:
    async with session.post(url, data=payload) as response:
        return await response.json()
```

## Security Settings

### CORS (Cross-Origin Resource Sharing)

In production, restrict CORS to your frontend domain:

```python
# In backend/main.py
app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://yourdomain.com"],  # Your frontend URL
    allow_credentials=True,
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)
```

### Rate Limiting

Add rate limiting to prevent abuse:

```python
from slowapi import Limiter
from slowapi.util import get_remote_address

limiter = Limiter(key_func=get_remote_address)

@app.post("/api/order")
@limiter.limit("10/minute")  # Max 10 orders per minute
async def place_order(request: Request, order: OrderRequest):
    # ... order placement logic
```

## Testing Configuration

### Mock Mode

For testing without real API calls:

```python
# In backend/config.py
class Settings(BaseSettings):
    # ... other settings
    mock_mode: bool = False  # Set to True for testing
```

Then in clients:

```python
if settings.mock_mode:
    return {"stat": "Ok", "norenordno": "MOCK_ORDER_123"}
```

## Backup Configuration

### Database Connection (if using)

```python
DATABASE_URL = "postgresql://user:password@localhost:5432/trading_db"
```

### Redis Cache (for market data)

```python
REDIS_HOST = "localhost"
REDIS_PORT = 6379
REDIS_DB = 0
```

## Monitoring

### Health Check

The `/health` endpoint provides system status:

```json
{
  "status": "healthy",
  "websocket_connected": true,
  "shoonya_logged_in": true,
  "active_subscriptions": 26
}
```

Monitor this endpoint for uptime checks.

## Support

For configuration issues:
1. Check `.env` file is properly formatted
2. Verify API credentials are correct
3. Ensure all required packages are installed
4. Check firewall/network settings for WebSocket connectivity

