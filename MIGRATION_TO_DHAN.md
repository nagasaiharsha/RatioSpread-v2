# Migration from Shoonya to Dhan for Order Management

## Overview

Your trading system has been successfully migrated to use **Dhan** for order management while still using **Dhan WebSocket** for real-time market data feeds.

## What Changed

### Backend Changes

1. **`requirements.txt`**: Added `dhanhq` Python SDK
2. **`backend/dhan_client.py`**: Extended with order management methods:
   - `place_order()` - Place buy/sell orders
   - `get_order_book()` - Fetch order book
   - `get_positions()` - Get current positions
   - `cancel_order()` - Cancel an order
   - `modify_order()` - Modify an existing order

3. **`backend/main.py`**: Updated API endpoints to use Dhan instead of Shoonya:
   - `/api/login` - Now verifies Dhan credentials (token-based auth)
   - `/api/order` - Places orders via Dhan API
   - `/api/positions` - Fetches positions from Dhan
   - `/api/orderbook` - Fetches order book from Dhan

4. **`frontend/src/App.js`**: Updated comments to reflect Dhan authentication

### What Stayed the Same

- **Shoonya client** (`backend/shoonya_client.py`) is still in the codebase but not used
- **Dhan WebSocket** continues to provide real-time market data
- **Frontend UI** remains unchanged
- **API endpoints** maintain the same interface for compatibility

## Configuration Required

### 1. Install Dependencies

```bash
# For backend
pip install -r requirements.txt
```

### 2. Update Environment Variables

Make sure your `.env` file has the following Dhan credentials:

```bash
# Dhan API Configuration (REQUIRED)
DHAN_CLIENT_ID=your_dhan_client_id
DHAN_ACCESS_TOKEN=your_dhan_access_token

# Other settings
DEFAULT_EXCHANGE=NFO
DEFAULT_PRODUCT=MARGIN
BACKEND_HOST=0.0.0.0
BACKEND_PORT=8000
```

### 3. Get Dhan API Credentials

1. **Sign up at [Dhan](https://dhan.co/)**
2. **Open a trading account** (if not already done)
3. **Navigate to API Settings** in your Dhan account
4. **Generate Access Token**:
   - Go to Settings → API → Generate Token
   - Note down your **Client ID** and **Access Token**
5. **Update your `.env` file** with these credentials

## Key Differences: Shoonya vs Dhan

### Authentication

**Shoonya:**
- Required login with username, password, TOTP, vendor code, API key
- Generated session token valid for a day

**Dhan:**
- Uses long-lived access token
- No separate login required - token is configured once
- Token-based authentication in all API calls

### Parameter Mapping

The migration maintains API compatibility by automatically mapping parameters:

| Shoonya Term | Dhan Term | Notes |
|--------------|-----------|-------|
| `retention` | `validity` | DAY, IOC |
| `product: NRML` | `product_type: MARGIN` | Normal/Margin |
| `product: MIS` | `product_type: INTRA` | Intraday |
| `transaction_type: B` | `transaction_type: BUY` | Buy orders |
| `transaction_type: S` | `transaction_type: SELL` | Sell orders |
| `order_type: MKT` | `order_type: MARKET` | Market orders |
| `order_type: LMT` | `order_type: LIMIT` | Limit orders |

### Order Response Format

Responses are normalized to maintain compatibility:
```python
# Success response
{
    "stat": "Ok",
    "norenordno": "order_id_from_dhan",
    "dhan_response": {...}  # Full Dhan response
}

# Error response
{
    "stat": "Not_Ok",
    "emsg": "error_message",
    "dhan_response": {...}  # Full Dhan response
}
```

## Order Management Examples

### Place a Market Order

```python
# Via API
POST /api/order
{
    "exchange": "NFO",
    "tradingsymbol": "NIFTY24NOV21000CE",
    "transaction_type": "B",  # or "BUY"
    "quantity": 50,
    "price": 0,
    "product": "MARGIN",  # or "INTRADAY"
    "order_type": "MARKET",
    "retention": "DAY",
    "remarks": "Option buy"
}
```

### Place a Limit Order

```python
POST /api/order
{
    "exchange": "NFO",
    "tradingsymbol": "NIFTY24NOV21000PE",
    "transaction_type": "S",  # or "SELL"
    "quantity": 50,
    "price": 150.50,
    "product": "MARGIN",
    "order_type": "LIMIT",
    "retention": "DAY",
    "remarks": "Option sell"
}
```

### Get Order Book

```python
GET /api/orderbook

Response:
{
    "status": "success",
    "data": [
        {
            "orderId": "12345",
            "orderStatus": "TRADED",
            "tradingSymbol": "NIFTY24NOV21000CE",
            ...
        }
    ]
}
```

### Get Positions

```python
GET /api/positions

Response:
{
    "status": "success",
    "data": [
        {
            "dhanClientId": "your_client_id",
            "tradingSymbol": "NIFTY24NOV21000CE",
            "positionType": "LONG",
            "netQty": 50,
            ...
        }
    ]
}
```

## Testing the Migration

### 1. Start the Backend

```bash
# Windows
.\start_backend.bat

# Linux/Mac
./start_backend.sh
```

### 2. Verify Dhan Authentication

```bash
curl -X POST http://localhost:8000/api/login

# Expected response:
{
    "status": "success",
    "message": "Dhan authentication ready (token-based)",
    "client_id": "your_client_id"
}
```

### 3. Test Order Placement (Paper Trading)

**Important:** Test with small quantities or paper trading account first!

```bash
curl -X POST http://localhost:8000/api/order \
  -H "Content-Type: application/json" \
  -d '{
    "exchange": "NFO",
    "tradingsymbol": "NIFTY24DEC21000CE",
    "transaction_type": "BUY",
    "quantity": 50,
    "price": 0,
    "product": "INTRADAY",
    "order_type": "MARKET",
    "retention": "DAY",
    "remarks": "Test order"
  }'
```

## Troubleshooting

### Error: "Dhan credentials not configured"

**Solution:** Check your `.env` file has `DHAN_CLIENT_ID` and `DHAN_ACCESS_TOKEN` set correctly.

### Error: "Order placement failed"

**Possible causes:**
1. Invalid access token - regenerate from Dhan portal
2. Insufficient funds
3. Invalid symbol or exchange
4. Market closed
5. Invalid quantity (must be in lot size multiples)

**Solution:** Check the `dhan_response` field in the error for detailed error message from Dhan.

### Orders Not Showing in Dhan App

**Solution:** 
- Ensure you're using the correct Client ID
- Check if orders are placed on the correct exchange segment
- Verify the access token is for the correct Dhan account

### WebSocket Connection Issues

**Note:** WebSocket still uses Dhan feed and should work as before. If you face issues:
1. Verify `DHAN_ACCESS_TOKEN` is valid
2. Check network connectivity
3. Check backend logs for WebSocket errors

## Rollback Instructions

If you need to rollback to Shoonya:

1. **Restore `backend/main.py`** endpoints to use `shoonya_client`
2. **Update login endpoint** to call `shoonya_client.login()`
3. **Ensure `.env` has Shoonya credentials**
4. **Remove or comment out** `from dhanhq import dhanhq` in `dhan_client.py`

## Benefits of Dhan

1. **Simpler Authentication** - Token-based, no daily login
2. **Better API Documentation** - Comprehensive docs at [docs.dhanhq.co](https://docs.dhanhq.co)
3. **Modern SDK** - Well-maintained Python SDK
4. **Advanced Features** - Support for Super Orders, extended validity
5. **Unified Platform** - Market data and orders on same platform

## Support

- **Dhan API Documentation:** [https://docs.dhanhq.co](https://docs.dhanhq.co)
- **Dhan Support:** Contact Dhan customer support for API-related issues
- **GitHub Issues:** Report bugs or request features

## Next Steps

1. ✅ Install dependencies (`pip install -r requirements.txt`)
2. ✅ Configure Dhan credentials in `.env`
3. ✅ Test authentication endpoint
4. ✅ Place test orders with small quantities
5. ✅ Monitor order book and positions
6. ✅ Integrate with your trading strategies

---

**Migration completed successfully! 🎉**

Your system now uses Dhan for order management with backward-compatible API interface.

