# Quick Start Guide - Dhan Integration

## 🚀 Get Started in 3 Steps

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 2: Configure Dhan Credentials

Create or edit `.env` file in the project root:

```bash
# Get these from Dhan → Settings → API
DHAN_CLIENT_ID=1234567890
DHAN_ACCESS_TOKEN=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...

# Optional (defaults shown)
DEFAULT_EXCHANGE=NFO
DEFAULT_PRODUCT=MARGIN
BACKEND_HOST=0.0.0.0
BACKEND_PORT=8000
```

### Step 3: Start the System

**Windows:**
```bash
# Terminal 1 - Backend
.\start_backend.bat

# Terminal 2 - Frontend
.\start_frontend.bat
```

**Linux/Mac:**
```bash
# Terminal 1 - Backend
./start_backend.sh

# Terminal 2 - Frontend
./start_frontend.sh
```

## 🔑 Getting Dhan API Credentials

1. Visit [https://dhan.co/](https://dhan.co/) and sign in
2. Go to **Settings** (gear icon)
3. Click on **API**
4. Click **Generate Token** button
5. Copy your:
   - **Client ID** (e.g., `1234567890`)
   - **Access Token** (long JWT string)
6. Paste them in your `.env` file

## ✅ Verify Setup

Test authentication:
```bash
curl -X POST http://localhost:8000/api/login
```

Expected output:
```json
{
  "status": "success",
  "message": "Dhan authentication ready (token-based)",
  "client_id": "1234567890"
}
```

## 📝 Example: Place Your First Order

### Via API (cURL)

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
    "remarks": "My first order"
  }'
```

### Via Frontend

1. Open `http://localhost:3000`
2. Click **Login** button
3. Select strike price from option chain
4. Enter lot quantity
5. Click **Buy** or **Sell**

## 🎯 Common Order Examples

### Market Order (Buy Call Option)

```json
{
  "exchange": "NFO",
  "tradingsymbol": "NIFTY24DEC21000CE",
  "transaction_type": "BUY",
  "quantity": 50,
  "price": 0,
  "product": "INTRADAY",
  "order_type": "MARKET",
  "retention": "DAY"
}
```

### Limit Order (Sell Put Option)

```json
{
  "exchange": "NFO",
  "tradingsymbol": "NIFTY24DEC20500PE",
  "transaction_type": "SELL",
  "quantity": 100,
  "price": 125.50,
  "product": "MARGIN",
  "order_type": "LIMIT",
  "retention": "DAY"
}
```

### Stop Loss Order

```json
{
  "exchange": "NFO",
  "tradingsymbol": "BANKNIFTY24DEC45000CE",
  "transaction_type": "SELL",
  "quantity": 25,
  "price": 0,
  "product": "INTRADAY",
  "order_type": "STOP_LOSS",
  "retention": "DAY"
}
```

## 📊 Check Positions and Orders

### Get Positions
```bash
curl http://localhost:8000/api/positions
```

### Get Order Book
```bash
curl http://localhost:8000/api/orderbook
```

## ⚙️ Configuration Options

### Exchange Segments
- `NSE` - NSE Equity
- `BSE` - BSE Equity
- `NFO` - NSE Futures & Options
- `BFO` - BSE Futures & Options
- `MCX` - Commodity

### Product Types
- `INTRADAY` - Intraday/MIS (higher leverage, must exit today)
- `MARGIN` - Normal/NRML (lower leverage, can carry forward)
- `CNC` - Cash & Carry (delivery)

### Order Types
- `MARKET` - Immediate execution at market price
- `LIMIT` - Execute at specified price or better
- `STOP_LOSS` - Trigger when price reaches stop level

### Validity
- `DAY` - Valid until end of trading day
- `IOC` - Immediate or Cancel

## 🛠️ Troubleshooting

### Error: "Module 'dhanhq' not found"
```bash
pip install dhanhq
```

### Error: "Dhan credentials not configured"
Check your `.env` file has both:
- `DHAN_CLIENT_ID`
- `DHAN_ACCESS_TOKEN`

### Error: "Invalid access token"
1. Go to Dhan → Settings → API
2. Delete old token
3. Generate new token
4. Update `.env` file
5. Restart backend

### Orders Rejected
- Check if market is open
- Verify sufficient funds
- Ensure quantity is in lot size multiples
- Check symbol format (use Dhan symbol format)

## 📚 Need More Help?

- **Full Migration Guide**: [MIGRATION_TO_DHAN.md](MIGRATION_TO_DHAN.md)
- **API Documentation**: [API_DOCUMENTATION.md](API_DOCUMENTATION.md)
- **Dhan API Docs**: [https://docs.dhanhq.co](https://docs.dhanhq.co)
- **Configuration Details**: [CONFIGURATION.md](CONFIGURATION.md)

## ⚠️ Important Notes

1. **Test First**: Always test with paper trading or small quantities
2. **Risk Management**: Use stop losses and position sizing
3. **Token Security**: Never commit `.env` file to git
4. **Market Hours**: Orders can only be placed during market hours
5. **Lot Size**: Option quantities must be in lot size multiples

## 🎉 You're Ready to Trade!

Your system is now configured to use Dhan for order management. Start small, test thoroughly, and scale up gradually.

**Happy Trading! 📈**

