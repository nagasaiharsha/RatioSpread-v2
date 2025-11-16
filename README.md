# Ratio Spread Option Trading System

A professional option trading web application with real-time market data from Dhan and order execution via Shoonya API.

## Features

- **Real-time Market Data**: Live option chain data via Dhan WebSocket
- **Order Management**: Execute buy/sell orders through Shoonya API
- **Option Chain Display**: 6 strikes OTM + ATM for both Calls and Puts (13 strikes total)
- **Lot-based Trading**: Input number of lots for each strike
- **Professional UI**: Clean, responsive interface for quick trading decisions

## Architecture

- **Backend**: FastAPI (Python)
  - Shoonya API integration for order placement
  - Dhan WebSocket for real-time data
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
# Edit .env with your Shoonya and Dhan credentials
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

- `POST /api/login`: Login to Shoonya
- `POST /api/order`: Place order (buy/sell)
- `GET /api/positions`: Get current positions
- `GET /api/orderbook`: Get order history
- `WS /ws`: WebSocket for real-time market data

## Configuration

Edit `.env` file for:
- Shoonya API credentials
- Dhan API credentials
- Trading parameters (exchange, product type, etc.)

## Usage

1. Ensure both backend and frontend servers are running
2. The frontend will automatically connect to the WebSocket for live data
3. Select strike, enter lot quantity, and click Buy/Sell
4. Orders are executed via Shoonya API

## Security Notes

- Never commit `.env` file with real credentials
- Use proper authentication in production
- Implement rate limiting for API calls
- Add order validation and risk management

## License

MIT

