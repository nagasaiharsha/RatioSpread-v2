# Ratio Spread Option Trading System

A professional option trading web application with real-time market data and order execution via **Dhan API**.

## Features

- **Real-time Market Data**: Live option chain data via Dhan WebSocket
- **Order Management**: Execute buy/sell orders through **Dhan API**
- **Option Chain Display**: 6 strikes OTM + ATM for both Calls and Puts (13 strikes total)
- **Lot-based Trading**: Input number of lots for each strike
- **Professional UI**: Clean, responsive interface for quick trading decisions
- **Token-based Authentication**: Simple, secure authentication with Dhan access token

## Architecture

- **Backend**: FastAPI (Python)
  - **Dhan API integration** for order placement and management
  - Dhan WebSocket for real-time market data
  - WebSocket server for frontend data streaming
  
- **Frontend**: React with modern UI
  - Real-time LTP updates
  - Buy/Sell buttons for each strike
  - Lot quantity input

## Setup

### Backend Setup

1. Install Python dependencies:
```bash
pip install -r requirements.txt
```

2. Configure credentials:
```bash
cp .env.example .env
# Edit .env with your Dhan credentials
```

Required environment variables:
```bash
DHAN_CLIENT_ID=your_client_id
DHAN_ACCESS_TOKEN=your_access_token
DEFAULT_EXCHANGE=NFO
DEFAULT_PRODUCT=MARGIN
```

3. Run the FastAPI server:
```bash
cd backend
python main.py
```

The backend will run on `http://localhost:8000`

### Frontend Setup

1. Install Node dependencies:
```bash
cd frontend
npm install
```

2. Start the development server:
```bash
npm start
```

The frontend will run on `http://localhost:3000`

## API Endpoints

- `POST /api/login`: Verify Dhan authentication
- `POST /api/order`: Place order (buy/sell) via Dhan
- `GET /api/positions`: Get current positions from Dhan
- `GET /api/orderbook`: Get order history from Dhan
- `WS /ws`: WebSocket for real-time market data

## Configuration

Edit `.env` file for:
- Dhan API credentials (Client ID and Access Token)
- Trading parameters (exchange, product type, etc.)

Get your Dhan credentials:
1. Sign up at [Dhan](https://dhan.co/)
2. Go to Settings → API → Generate Token
3. Copy Client ID and Access Token to `.env`

## Usage

1. Ensure both backend and frontend servers are running
2. The frontend will automatically connect to the WebSocket for live data
3. Click "Login" to verify Dhan authentication
4. Select strike, enter lot quantity, and click Buy/Sell
5. Orders are executed via **Dhan API**

## Migration from Shoonya

If you're migrating from Shoonya, see [MIGRATION_TO_DHAN.md](MIGRATION_TO_DHAN.md) for detailed instructions.

## Security Notes

- Never commit `.env` file with real credentials
- Use proper authentication in production
- Implement rate limiting for API calls
- Add order validation and risk management

## License

MIT

