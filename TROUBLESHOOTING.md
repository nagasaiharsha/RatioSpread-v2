# Troubleshooting Guide

Common issues and their solutions for the Option Trading System.

---

## Installation Issues

### Python Virtual Environment

**Problem**: `venv: command not found`

**Solution**:
```bash
# Ubuntu/Debian
sudo apt install python3-venv

# macOS
brew install python3

# Windows
# Python installer includes venv by default
```

---

**Problem**: `pip: command not found`

**Solution**:
```bash
# Linux
python3 -m ensurepip --upgrade

# Windows
python -m ensurepip --upgrade
```

---

### Dependencies Installation

**Problem**: `Failed to install requirements.txt`

**Solution**:
```bash
# Upgrade pip first
pip install --upgrade pip

# Install with verbose output
pip install -r requirements.txt -v

# If specific package fails, install individually
pip install fastapi uvicorn websockets pydantic python-dotenv aiohttp requests pydantic-settings
```

---

**Problem**: `npm: command not found`

**Solution**:
```bash
# Install Node.js which includes npm
# Visit: https://nodejs.org/

# Verify installation
node --version
npm --version
```

---

**Problem**: `npm install` fails with permission errors

**Solution**:
```bash
# Don't use sudo! Instead, fix npm permissions
mkdir ~/.npm-global
npm config set prefix '~/.npm-global'
echo 'export PATH=~/.npm-global/bin:$PATH' >> ~/.profile
source ~/.profile

# Then retry
cd frontend
npm install
```

---

## Backend Issues

### Server Won't Start

**Problem**: `ModuleNotFoundError: No module named 'fastapi'`

**Solution**:
```bash
# Ensure virtual environment is activated
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

# Reinstall dependencies
pip install -r requirements.txt
```

---

**Problem**: `Address already in use: Port 8000`

**Solution**:
```bash
# Linux/Mac
lsof -ti:8000 | xargs kill -9

# Windows
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Or change port in .env
BACKEND_PORT=8001
```

---

**Problem**: `uvicorn: command not found`

**Solution**:
```bash
# Ensure virtual environment is activated
source venv/bin/activate

# Run directly with Python
python -m uvicorn backend.main:app --host 0.0.0.0 --port 8000
```

---

### Authentication Issues

**Problem**: `Login failed: Invalid credentials`

**Solution**:
1. Verify `.env` file exists and has correct credentials
2. Check for extra spaces in `.env` values
3. Verify credentials on Shoonya website
4. Ensure VENDOR_CODE and API_KEY are correct
5. Check if your Shoonya account is active

```bash
# Test credentials manually
cat .env | grep SHOONYA
```

---

**Problem**: `TOTP factor required`

**Solution**:
- Shoonya might require two-factor authentication
- Update `shoonya_client.py` to handle TOTP:

```python
payload = {
    # ...existing fields...
    "factor2": "YOUR_TOTP_CODE",  # Get from authenticator app
}
```

---

**Problem**: `Session expired`

**Solution**:
- Re-login via `/api/login` endpoint
- Session tokens expire after 24 hours
- Implement auto-refresh in production

---

### WebSocket Issues

**Problem**: `Dhan WebSocket connection failed`

**Solution**:
1. Verify Dhan credentials in `.env`
2. Check internet connectivity
3. Test WebSocket URL:

```bash
# Test connection
wscat -c wss://api-feed.dhan.co
```

4. Check firewall/antivirus settings
5. Ensure port 443 (WSS) is not blocked

---

**Problem**: `WebSocket keeps disconnecting`

**Solution**:
- Check network stability
- Implement reconnection logic (already included)
- Increase ping/pong interval:

```python
# In dhan_client.py
self.ws = await websockets.connect(
    self.WS_URL,
    ping_interval=30,  # Increase from 20
    ping_timeout=30
)
```

---

**Problem**: `No market data received`

**Solution**:
1. Verify instruments are subscribed
2. Check security IDs are correct
3. Ensure market is open
4. Check console for subscription errors
5. Verify Dhan API token is valid

```python
# Add debug logging
logger.info(f"Subscribed to: {instruments}")
```

---

## Frontend Issues

### React App Won't Start

**Problem**: `npm start` fails

**Solution**:
```bash
# Delete node_modules and reinstall
rm -rf node_modules package-lock.json
npm install

# Clear npm cache
npm cache clean --force
npm install
```

---

**Problem**: `Port 3000 is already in use`

**Solution**:
```bash
# Linux/Mac
lsof -ti:3000 | xargs kill -9

# Windows
netstat -ano | findstr :3000
taskkill /PID <PID> /F

# Or use different port
PORT=3001 npm start
```

---

**Problem**: `Module not found: Can't resolve 'axios'`

**Solution**:
```bash
cd frontend
npm install axios
```

---

### Connection Issues

**Problem**: `WebSocket connection to 'ws://localhost:8000/ws' failed`

**Solution**:
1. Ensure backend is running
2. Check backend URL in `App.js`:

```javascript
const WS_URL = 'ws://localhost:8000/ws';  // Verify this
```

3. Check browser console for errors
4. Verify firewall allows WebSocket connections

---

**Problem**: `Network Error` when placing orders

**Solution**:
1. Verify backend is running
2. Check API URL in `App.js`:

```javascript
const API_URL = 'http://localhost:8000';  // Verify this
```

3. Check CORS settings in `backend/main.py`
4. Test API directly:

```bash
curl http://localhost:8000
```

---

**Problem**: `CORS policy: No 'Access-Control-Allow-Origin' header`

**Solution**:
Update CORS settings in `backend/main.py`:

```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # Add your frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

---

## Trading Issues

### Order Placement

**Problem**: `Order placement failed: Not logged in`

**Solution**:
1. Click "Login to Shoonya" button first
2. Verify login was successful
3. Check browser console for errors
4. Re-login if session expired

---

**Problem**: `Order placement failed: Insufficient funds`

**Solution**:
1. Check account balance
2. Verify margin requirements
3. Use smaller lot quantities
4. Check if you have sufficient margin for the product type (NRML/MIS)

---

**Problem**: `Order placement failed: Invalid symbol`

**Solution**:
1. Verify symbol format: `SYMBOL + EXPIRY + STRIKE + CE/PE`
   - Example: `NIFTY24NOV21000CE`
2. Check expiry date format: `DDMMMYY`
3. Ensure strike price exists
4. Verify option type is CE or PE

---

**Problem**: `Order rejected: Market closed`

**Solution**:
- NSE F&O trading hours: 9:15 AM to 3:30 PM IST
- Cannot place orders outside trading hours
- Use limit orders during volatile periods

---

**Problem**: `Order failed: RMS rejection`

**Solution**:
1. Risk Management System rejection
2. Check position limits
3. Verify order quantity is within limits
4. Contact broker for RMS settings

---

### Data Issues

**Problem**: `LTP shows 0 or --`

**Solution**:
1. No trades have occurred for that strike
2. Strike is far OTM with no liquidity
3. Market is closed
4. WebSocket not connected
5. Instrument not subscribed properly

Check subscription:
```javascript
console.log('Subscribed instruments:', instruments);
```

---

**Problem**: `LTP not updating in real-time`

**Solution**:
1. Check WebSocket connection status
2. Verify green indicator is showing
3. Check browser console for errors
4. Reconnect by refreshing page
5. Ensure Dhan WebSocket is connected

---

**Problem**: `Incorrect strike prices displayed`

**Solution**:
1. Verify spot price is correct
2. Check strike interval (default 50)
3. Adjust spot price to update strikes
4. Clear browser cache

---

## Performance Issues

**Problem**: `Slow order execution`

**Solution**:
1. Use market orders for instant execution
2. Check internet connection speed
3. Verify server is not overloaded
4. Consider using MIS for better margin
5. Check broker's server status

---

**Problem**: `High CPU usage`

**Solution**:
1. Limit number of subscribed instruments
2. Reduce update frequency
3. Close unused browser tabs
4. Optimize React re-renders
5. Use production build for frontend

---

**Problem**: `Memory leak in browser`

**Solution**:
1. Refresh page periodically
2. Close WebSocket on unmount
3. Clear old data from state
4. Use React DevTools to profile

---

## Windows-Specific Issues

**Problem**: Scripts won't run (`.sh` files)

**Solution**:
Use `.bat` versions instead:
```bash
setup.bat
start_backend.bat
start_frontend.bat
```

---

**Problem**: `'python' is not recognized`

**Solution**:
```bash
# Add Python to PATH
# Or use:
py -3 -m venv venv
py -3 backend/main.py
```

---

**Problem**: Virtual environment activation fails

**Solution**:
```bash
# Try different activation methods
venv\Scripts\activate.bat
venv\Scripts\activate.ps1  # PowerShell
```

---

## Linux/Mac-Specific Issues

**Problem**: Permission denied when running scripts

**Solution**:
```bash
chmod +x setup.sh
chmod +x start_backend.sh
chmod +x start_frontend.sh
```

---

**Problem**: `pip` installs in system Python

**Solution**:
```bash
# Always activate venv first
source venv/bin/activate

# Verify correct Python
which python  # Should show venv path
```

---

## Configuration Issues

**Problem**: `.env` file not loading

**Solution**:
1. Verify file is named exactly `.env` (not `.env.txt`)
2. File must be in project root directory
3. No spaces around `=` in env variables
4. Use quotes for values with spaces

```bash
# Correct
SHOONYA_USER_ID=ABC123

# Incorrect
SHOONYA_USER_ID = ABC123
```

---

**Problem**: Environment variables not updating

**Solution**:
1. Restart backend server after editing `.env`
2. Clear Python cache: `rm -rf __pycache__`
3. Deactivate and reactivate venv

---

## Debugging Tips

### Enable Debug Logging

```python
# In backend/main.py
import logging
logging.basicConfig(level=logging.DEBUG)
```

### Check Backend Logs

```bash
# Run backend in verbose mode
cd backend
python main.py 2>&1 | tee backend.log
```

### Check Frontend Logs

Open browser console (F12) and check:
- Console tab for JavaScript errors
- Network tab for API calls
- WebSocket messages

### Test Individual Components

```python
# Test Shoonya client
from backend.shoonya_client import shoonya_client
response = shoonya_client.login()
print(response)
```

```python
# Test Dhan client
from backend.dhan_client import dhan_client
import asyncio
asyncio.run(dhan_client.connect())
```

---

## Getting More Help

### Collect Debug Information

When reporting issues, provide:

1. Error message (full text)
2. Backend logs
3. Browser console errors
4. Operating system and version
5. Python version: `python --version`
6. Node version: `node --version`
7. Steps to reproduce

### Check Status

```bash
# Backend health
curl http://localhost:8000

# Frontend health
curl http://localhost:3000

# WebSocket test
wscat -c ws://localhost:8000/ws
```

### Clean Install

If all else fails:

```bash
# Remove everything
rm -rf venv frontend/node_modules

# Start fresh
./setup.sh  # or setup.bat on Windows
```

---

## Common Error Messages

| Error | Cause | Solution |
|-------|-------|----------|
| `Connection refused` | Server not running | Start backend |
| `404 Not Found` | Wrong URL | Check API_URL |
| `401 Unauthorized` | Not logged in | Login first |
| `403 Forbidden` | Invalid credentials | Check .env |
| `500 Internal Server Error` | Backend error | Check logs |
| `WebSocket closed` | Connection lost | Reconnect |
| `EADDRINUSE` | Port in use | Kill process or use different port |

---

## Still Having Issues?

1. Review all documentation
2. Check API credentials
3. Verify network connectivity
4. Test with minimal configuration
5. Enable debug logging
6. Check firewall/antivirus
7. Try on different network
8. Consult broker support (Shoonya/Dhan)

---

## Prevention

### Best Practices

1. Always use virtual environment
2. Keep dependencies updated
3. Regular backups of configuration
4. Test in development first
5. Monitor logs regularly
6. Use version control (git)
7. Document custom changes
8. Keep credentials secure

---

## Emergency Procedures

### System Unresponsive

1. Stop all servers (Ctrl+C)
2. Kill hanging processes
3. Restart backend
4. Restart frontend
5. Clear browser cache
6. Check system resources

### Data Corruption

1. Stop all services
2. Backup current state
3. Restore from backup
4. Verify configuration
5. Test before going live

### Security Breach

1. Immediately revoke API keys
2. Change all passwords
3. Review logs for suspicious activity
4. Contact broker
5. Investigate breach source

---

Remember: **Test everything with small quantities first!**

