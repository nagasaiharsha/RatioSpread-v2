# API Documentation

## Base URL

- **Development**: `http://localhost:8000`
- **Production**: `https://your-domain.com`

## Authentication

This API uses **Dhan token-based authentication**. Configure `DHAN_CLIENT_ID` and `DHAN_ACCESS_TOKEN` in your `.env` file. Call `/api/login` to verify authentication is configured correctly.

---

## REST API Endpoints

### 1. Health Check

Check if the server is running.

**Endpoint**: `GET /`

**Response**:
```json
{
  "message": "Option Trading System API",
  "version": "1.0.0",
  "status": "running"
}
```

---

### 2. Verify Dhan Authentication

Verify that Dhan credentials are configured correctly.

**Endpoint**: `POST /api/login`

**Request Body**: None (uses credentials from environment)

**Response**:
```json
{
  "status": "success",
  "message": "Dhan authentication ready (token-based)",
  "client_id": "YOUR_CLIENT_ID"
}
```

**Error Response**:
```json
{
  "detail": "Dhan credentials not configured. Please check DHAN_CLIENT_ID and DHAN_ACCESS_TOKEN in .env file"
}
```

**HTTP Status Codes**:
- `200`: Success
- `401`: Unauthorized (credentials not configured)
- `500`: Server error

---

### 3. Place Order

Place a buy or sell order via Dhan API.

**Endpoint**: `POST /api/order`

**Request Body**:
```json
{
  "exchange": "NFO",
  "tradingsymbol": "NIFTY24NOV21000CE",
  "transaction_type": "BUY",
  "quantity": 50,
  "price": 0,
  "product": "MARGIN",
  "order_type": "MARKET",
  "retention": "DAY",
  "remarks": "Ratio spread entry"
}
```

**Parameters**:
- `exchange` (string): Exchange segment (NSE, BSE, NFO, BFO, MCX)
- `tradingsymbol` (string): Trading symbol (e.g., NIFTY24NOV21000CE)
- `transaction_type` (string): "BUY" or "SELL" (also accepts "B" or "S")
- `quantity` (integer): Number of lots (must be > 0)
- `price` (float): Order price (0 for market order)
- `product` (string): Product type (MARGIN/INTRADAY/CNC)
- `order_type` (string): Order type (MARKET/LIMIT/STOP_LOSS)
- `retention` (string): Order validity (DAY/IOC)
- `remarks` (string): Optional order remarks/tag

**Response**:
```json
{
  "status": "success",
  "message": "Order placed successfully via Dhan",
  "order_id": "24112800012345"
}
```

**Error Response**:
```json
{
  "detail": "Order placement failed: Insufficient funds"
}
```

**HTTP Status Codes**:
- `200`: Order placed successfully
- `400`: Invalid order parameters
- `401`: Not logged in
- `500`: Server error

---

### 4. Get Positions

Fetch current open positions.

**Endpoint**: `GET /api/positions`

**Response**:
```json
{
  "status": "success",
  "data": [
    {
      "symbol": "NIFTY24NOV21000CE",
      "netqty": "50",
      "netavgprc": "150.50",
      "pnl": "1250.00",
      "product": "NRML"
    }
  ]
}
```

**HTTP Status Codes**:
- `200`: Success
- `400`: Failed to fetch positions
- `401`: Not logged in
- `500`: Server error

---

### 5. Get Order Book

Fetch order history.

**Endpoint**: `GET /api/orderbook`

**Response**:
```json
{
  "status": "success",
  "data": [
    {
      "norenordno": "24112800012345",
      "tradingsymbol": "NIFTY24NOV21000CE",
      "trantype": "B",
      "qty": "50",
      "prc": "150.50",
      "status": "COMPLETE",
      "remarks": "Ratio spread entry"
    }
  ]
}
```

**HTTP Status Codes**:
- `200`: Success
- `400`: Failed to fetch order book
- `401`: Not logged in
- `500`: Server error

---

### 6. Subscribe to Instruments

Subscribe to real-time market data for specific instruments.

**Endpoint**: `POST /api/subscribe`

**Request Body**:
```json
{
  "instruments": [
    {
      "ExchangeSegment": 2,
      "SecurityId": "52175"
    },
    {
      "ExchangeSegment": 2,
      "SecurityId": "52176"
    }
  ]
}
```

**Parameters**:
- `instruments` (array): List of instruments to subscribe
  - `ExchangeSegment` (integer): 1=NSE_EQ, 2=NSE_FNO, 3=MCX, 4=CDS
  - `SecurityId` (string): Instrument token from Dhan

**Response**:
```json
{
  "status": "success",
  "message": "Subscribed to 2 instruments"
}
```

**HTTP Status Codes**:
- `200`: Success
- `500`: Server error

---

### 7. Get Market Data

Get cached market data for all subscribed instruments.

**Endpoint**: `GET /api/market-data`

**Response**:
```json
{
  "status": "success",
  "data": {
    "52175": {
      "security_id": "52175",
      "ltp": 150.50,
      "volume": 125000,
      "oi": 2500000,
      "timestamp": "2024-11-28T10:30:45"
    },
    "52176": {
      "security_id": "52176",
      "ltp": 145.75,
      "volume": 98000,
      "oi": 1800000,
      "timestamp": "2024-11-28T10:30:45"
    }
  }
}
```

**HTTP Status Codes**:
- `200`: Success

---

## WebSocket API

### Connection

**Endpoint**: `ws://localhost:8000/ws` (development)
**Endpoint**: `wss://your-domain.com/ws` (production)

### Client to Server Messages

#### 1. Subscribe to Instruments

```json
{
  "type": "subscribe",
  "instruments": [
    {
      "ExchangeSegment": 2,
      "SecurityId": "52175"
    }
  ]
}
```

#### 2. Ping

```json
{
  "type": "ping"
}
```

### Server to Client Messages

#### 1. Subscription Acknowledgment

```json
{
  "type": "subscription_ack",
  "message": "Subscribed to 1 instruments"
}
```

#### 2. Market Data Update

```json
{
  "type": "market_data",
  "data": {
    "security_id": "52175",
    "ltp": 150.50,
    "volume": 125000,
    "oi": 2500000,
    "timestamp": "2024-11-28T10:30:45"
  }
}
```

#### 3. Pong

```json
{
  "type": "pong"
}
```

### WebSocket Connection Example

#### JavaScript (Browser)

```javascript
const ws = new WebSocket('ws://localhost:8000/ws');

ws.onopen = () => {
  console.log('Connected');
  
  // Subscribe to instruments
  ws.send(JSON.stringify({
    type: 'subscribe',
    instruments: [
      { ExchangeSegment: 2, SecurityId: "52175" }
    ]
  }));
};

ws.onmessage = (event) => {
  const message = JSON.parse(event.data);
  
  if (message.type === 'market_data') {
    console.log('LTP:', message.data.ltp);
  }
};

ws.onerror = (error) => {
  console.error('WebSocket error:', error);
};

ws.onclose = () => {
  console.log('Disconnected');
};
```

#### Python

```python
import asyncio
import websockets
import json

async def connect():
    uri = "ws://localhost:8000/ws"
    
    async with websockets.connect(uri) as websocket:
        # Subscribe
        await websocket.send(json.dumps({
            "type": "subscribe",
            "instruments": [
                {"ExchangeSegment": 2, "SecurityId": "52175"}
            ]
        }))
        
        # Receive messages
        while True:
            message = await websocket.recv()
            data = json.loads(message)
            
            if data["type"] == "market_data":
                print(f"LTP: {data['data']['ltp']}")

asyncio.run(connect())
```

---

## Error Handling

### Error Response Format

```json
{
  "detail": "Error message describing what went wrong"
}
```

### Common HTTP Status Codes

- `200`: Success
- `400`: Bad Request (invalid parameters)
- `401`: Unauthorized (not logged in)
- `404`: Not Found
- `500`: Internal Server Error

---

## Rate Limiting

**Recommended**: Implement rate limiting in production

- Orders: Max 10 per minute per user
- API calls: Max 60 per minute per user
- WebSocket messages: Max 100 per second

---

## Data Models

### Order Request

```typescript
interface OrderRequest {
  exchange: string;           // "NFO"
  tradingsymbol: string;      // "NIFTY24NOV21000CE"
  transaction_type: "B" | "S";
  quantity: number;           // > 0
  price: number;              // 0 for market order
  product: string;            // "NRML" | "MIS" | "CNC"
  order_type: string;         // "MKT" | "LMT" | "SL-MKT" | "SL-LMT"
  retention: string;          // "DAY" | "IOC"
  remarks?: string;
}
```

### Market Data

```typescript
interface MarketData {
  security_id: string;
  ltp: number;
  volume?: number;
  oi?: number;
  timestamp?: string;
}
```

### Position

```typescript
interface Position {
  symbol: string;
  netqty: string;
  netavgprc: string;
  pnl: string;
  product: string;
}
```

---

## Testing

### Test Login

```bash
curl -X POST http://localhost:8000/api/login
```

### Test Order Placement

```bash
curl -X POST http://localhost:8000/api/order \
  -H "Content-Type: application/json" \
  -d '{
    "exchange": "NFO",
    "tradingsymbol": "NIFTY24NOV21000CE",
    "transaction_type": "B",
    "quantity": 50,
    "price": 0,
    "product": "NRML",
    "order_type": "MKT"
  }'
```

### Test WebSocket

```javascript
const ws = new WebSocket('ws://localhost:8000/ws');
ws.onopen = () => {
  ws.send(JSON.stringify({ type: 'ping' }));
};
ws.onmessage = (e) => console.log(e.data);
```

---

## Support

For API issues:
- Check server logs
- Verify API credentials in `.env`
- Ensure proper network connectivity
- Test with provided curl examples

