# Quick Start Guide

Get your Option Trading System up and running in 5 minutes!

## Prerequisites

Before you begin, ensure you have:

- **Python 3.8+** installed ([Download](https://www.python.org/downloads/))
- **Node.js 14+** installed ([Download](https://nodejs.org/))
- **Shoonya API credentials** ([Sign up](https://shoonya.com/))
- **Dhan API credentials** ([Sign up](https://dhan.co/))

## Step 1: Download the Project

```bash
# Clone or download the project
cd /path/to/project
```

## Step 2: Run Setup

### On Linux/Mac:

```bash
chmod +x setup.sh
./setup.sh
```

### On Windows:

```bash
setup.bat
```

The setup script will:
- ✓ Check prerequisites
- ✓ Create Python virtual environment
- ✓ Install backend dependencies
- ✓ Install frontend dependencies
- ✓ Create `.env` template

## Step 3: Configure API Credentials

Edit the `.env` file with your API credentials:

```bash
# Shoonya API Credentials
SHOONYA_USER_ID=your_user_id
SHOONYA_PASSWORD=your_password
SHOONYA_VENDOR_CODE=your_vendor_code
SHOONYA_API_KEY=your_api_key
SHOONYA_IMEI=your_imei

# Dhan API Credentials
DHAN_CLIENT_ID=your_client_id
DHAN_ACCESS_TOKEN=your_access_token
```

### Where to Get Credentials:

**Shoonya:**
1. Sign up at [shoonya.com](https://shoonya.com/)
2. Go to Developer Portal
3. Generate API credentials

**Dhan:**
1. Sign up at [dhan.co](https://dhan.co/)
2. Go to API Settings
3. Generate access token

## Step 4: Start the Backend

### On Linux/Mac:

```bash
chmod +x start_backend.sh
./start_backend.sh
```

### On Windows:

```bash
start_backend.bat
```

The backend will start at `http://localhost:8000`

## Step 5: Start the Frontend

**Open a new terminal window**, then:

### On Linux/Mac:

```bash
chmod +x start_frontend.sh
./start_frontend.sh
```

### On Windows:

```bash
start_frontend.bat
```

The frontend will start at `http://localhost:3000`

## Step 6: Use the Application

1. **Open your browser** and go to `http://localhost:3000`

2. **Login to Shoonya** by clicking the login button

3. **Configure the option chain**:
   - Set symbol (NIFTY, BANKNIFTY, etc.)
   - Set expiry date (DDMMMYY format, e.g., 28NOV24)
   - Set spot price

4. **View option chain**:
   - 6 strikes below ATM (Out of the money Puts)
   - 1 ATM strike
   - 6 strikes above ATM (Out of the money Calls)

5. **Place orders**:
   - Enter lot quantity
   - Click "B" to buy or "S" to sell
   - Orders execute via Shoonya API

6. **Monitor real-time data**:
   - LTP updates via Dhan WebSocket
   - Green indicators show live data

## Troubleshooting

### Backend won't start

**Issue**: `ModuleNotFoundError`
**Solution**: Run setup script again or manually install:
```bash
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

**Issue**: `Login failed`
**Solution**: Check your `.env` file credentials are correct

### Frontend won't start

**Issue**: `Cannot find module`
**Solution**: Install dependencies:
```bash
cd frontend
npm install
```

**Issue**: `Port 3000 already in use`
**Solution**: Kill the process using port 3000 or choose a different port

### WebSocket not connecting

**Issue**: `WebSocket connection failed`
**Solution**: 
1. Ensure backend is running
2. Check firewall settings
3. Verify WebSocket URL in `frontend/src/App.js`

### Orders not placing

**Issue**: `Order placement failed`
**Solution**:
1. Ensure you're logged into Shoonya
2. Check trading symbols are correct
3. Verify sufficient funds in account
4. Check order parameters

## Common Commands

### Activate Python Environment

```bash
# Linux/Mac
source venv/bin/activate

# Windows
venv\Scripts\activate
```

### Install New Dependencies

```bash
# Backend
pip install package_name
pip freeze > requirements.txt

# Frontend
cd frontend
npm install package_name
```

### Check Server Status

```bash
# Test backend
curl http://localhost:8000

# Test frontend
curl http://localhost:3000
```

### View Logs

Backend logs are printed to console. For production, check:
- `logs/app.log` (if configured)
- System logs

## Next Steps

- Read [CONFIGURATION.md](CONFIGURATION.md) for advanced configuration
- Read [API_DOCUMENTATION.md](API_DOCUMENTATION.md) for API details
- Read [DEPLOYMENT.md](DEPLOYMENT.md) for production deployment

## Support

If you encounter issues:

1. Check the error message in terminal
2. Verify all prerequisites are installed
3. Ensure API credentials are correct
4. Check firewall/antivirus settings
5. Review logs for detailed errors

## Important Notes

⚠️ **Security**: Never share your `.env` file or API credentials

⚠️ **Testing**: Test with small quantities first

⚠️ **Real Money**: This system places real orders - use with caution

⚠️ **Market Hours**: Ensure market is open when testing

## Quick Reference

| Component | URL | Purpose |
|-----------|-----|---------|
| Frontend | http://localhost:3000 | User interface |
| Backend API | http://localhost:8000 | REST API |
| WebSocket | ws://localhost:8000/ws | Real-time data |
| API Docs | http://localhost:8000/docs | Swagger UI |

## System Architecture

```
┌─────────────┐         ┌──────────────┐         ┌─────────────┐
│   Browser   │ ◄─────► │   FastAPI    │ ◄─────► │   Shoonya   │
│  (React)    │         │   Backend    │         │     API     │
└─────────────┘         └──────────────┘         └─────────────┘
       ▲                        ▲
       │                        │
       │                        │
       │                 ┌──────────────┐
       └────────────────►│     Dhan     │
          WebSocket      │   WebSocket  │
                        └──────────────┘
```

Happy Trading! 📈📉

