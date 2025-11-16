# Getting Started - Complete Walkthrough

Welcome! This guide will take you from zero to trading in under 15 minutes.

---

## Table of Contents

1. [Before You Begin](#before-you-begin)
2. [Installation](#installation)
3. [Configuration](#configuration)
4. [First Run](#first-run)
5. [Understanding the Interface](#understanding-the-interface)
6. [Placing Your First Order](#placing-your-first-order)
7. [Monitoring Positions](#monitoring-positions)
8. [Best Practices](#best-practices)

---

## Before You Begin

### What You'll Need

✅ **Computer Requirements**:
- Windows 10+, macOS 10.14+, or Linux
- 4GB RAM minimum
- Internet connection (stable)
- Modern web browser (Chrome, Firefox, Edge, Safari)

✅ **Software**:
- Python 3.8 or higher
- Node.js 14 or higher
- Text editor (VS Code, Notepad++, etc.)

✅ **Trading Accounts**:
- Active Shoonya (Finvasia) account
- Active Dhan account
- API access enabled on both

✅ **Knowledge**:
- Basic understanding of options trading
- Familiarity with strike prices, calls, and puts
- Understanding of lot sizes and quantities

### ⚠️ Important Warnings

- This system places **REAL ORDERS** with **REAL MONEY**
- Start with **VERY SMALL QUANTITIES** to test
- Understand the risks of options trading
- Never trade with money you can't afford to lose
- Market can move against you rapidly

---

## Installation

### Step 1: Check Prerequisites

Open terminal/command prompt and verify installations:

```bash
# Check Python
python --version
# Should show: Python 3.8.x or higher

# Check Node.js
node --version
# Should show: v14.x.x or higher

# Check npm
npm --version
# Should show: 6.x.x or higher
```

**Don't have them?** Install from:
- Python: https://www.python.org/downloads/
- Node.js: https://nodejs.org/ (includes npm)

### Step 2: Run Setup Script

Navigate to the project directory:

```bash
cd F:\Strat
```

**On Windows**:
```bash
setup.bat
```

**On Linux/Mac**:
```bash
chmod +x setup.sh
./setup.sh
```

The setup will:
- Create Python virtual environment
- Install all backend dependencies
- Install all frontend dependencies
- Create `.env` template file

⏱️ This takes 2-5 minutes depending on internet speed.

### Step 3: Verify Installation

Check that everything installed correctly:

```bash
# Check backend dependencies
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
pip list

# Check frontend dependencies
cd frontend
npm list --depth=0
cd ..
```

---

## Configuration

### Step 1: Get API Credentials

#### For Shoonya (Finvasia):

1. Log in to https://shoonya.com/
2. Go to **Profile** → **Developer Portal**
3. Click **Generate API Credentials**
4. Note down:
   - User ID
   - Vendor Code
   - API Key
   - IMEI (you can use any unique identifier)

#### For Dhan:

1. Log in to https://dhan.co/
2. Go to **Settings** → **API Access**
3. Click **Generate Access Token**
4. Note down:
   - Client ID
   - Access Token

### Step 2: Configure .env File

Open `.env` file in a text editor:

```bash
# Windows
notepad .env

# Linux/Mac
nano .env
# or
code .env
```

Fill in your credentials:

```bash
# Shoonya API Credentials
SHOONYA_USER_ID=YOUR_USER_ID
SHOONYA_PASSWORD=YOUR_PASSWORD
SHOONYA_VENDOR_CODE=YOUR_VENDOR_CODE
SHOONYA_API_KEY=YOUR_API_KEY
SHOONYA_IMEI=YOUR_IMEI

# Dhan API Credentials
DHAN_CLIENT_ID=YOUR_CLIENT_ID
DHAN_ACCESS_TOKEN=YOUR_ACCESS_TOKEN

# Trading Configuration (leave as is for now)
DEFAULT_EXCHANGE=NFO
DEFAULT_PRODUCT=NRML
```

**Important**:
- Replace ALL placeholders with actual values
- No spaces around `=`
- No quotes needed for values
- Save the file

### Step 3: Verify Configuration

```bash
# Check if .env is properly formatted
cat .env  # Linux/Mac
type .env # Windows

# Should show your credentials (without revealing them publicly!)
```

---

## First Run

### Step 1: Start Backend Server

Open a terminal:

```bash
cd F:\Strat

# Windows
start_backend.bat

# Linux/Mac
./start_backend.sh
```

You should see:
```
==========================================
  Starting Backend Server
==========================================

INFO:     Started server process
INFO:     Waiting for application startup.
INFO:     Application startup complete.
INFO:     Uvicorn running on http://0.0.0.0:8000
```

✅ Backend is now running!

**Keep this terminal open** - don't close it.

### Step 2: Start Frontend

Open a **NEW** terminal (keep backend running):

```bash
cd F:\Strat

# Windows
start_frontend.bat

# Linux/Mac
./start_frontend.sh
```

You should see:
```
==========================================
  Starting Frontend Server
==========================================

Compiled successfully!

You can now view the app in the browser.

  Local:            http://localhost:3000
  On Your Network:  http://192.168.1.x:3000
```

✅ Frontend is now running!

Your browser should automatically open to http://localhost:3000

### Step 3: Verify Both Are Running

You should now have:
- ✅ Backend terminal running (showing logs)
- ✅ Frontend terminal running (showing logs)
- ✅ Browser open to http://localhost:3000

---

## Understanding the Interface

### Top Header

```
┌─────────────────────────────────────────────────────┐
│ 📊 Option Trading System        [🔐 Login to Shoonya] │
│    Ratio Spread Strategy Platform                    │
└─────────────────────────────────────────────────────┘
```

- **Title**: Application branding
- **Login Button**: Click to authenticate with Shoonya

### Status Bar

```
┌─────────────────────────────────────────────────────┐
│ ● WebSocket: Connected  ● Shoonya: Logged In       │
│   Data Source: Dhan WebSocket                       │
│   Order Execution: Shoonya API                      │
└─────────────────────────────────────────────────────┘
```

- **Green dot**: Connected/Active
- **Red dot**: Disconnected/Inactive
- Shows data source and order execution system

### Control Panel

```
┌─────────────────────────────────────────────────────┐
│ Symbol: NIFTY    Expiry: 28NOV24                   │
│ Spot Price: 21000    ATM Strike: 21000             │
└─────────────────────────────────────────────────────┘
```

- **Symbol**: Underlying (NIFTY, BANKNIFTY, etc.)
- **Expiry**: Option expiry date (DDMMMYY format)
- **Spot Price**: Current underlying price
- **ATM Strike**: Calculated at-the-money strike

### Option Chain Table

```
┌─────────────────────────────────────────────────────┐
│     📈 CALL OPTIONS    │ STRIKE │  📉 PUT OPTIONS     │
├─────────────────────────────────────────────────────┤
│ Lots | LTP  | B | S |   Price  | B | S | LTP | Lots │
├─────────────────────────────────────────────────────┤
│  1   | 150.50 |B|S|   20700   |B|S| 85.25|  1     │
│  1   | 145.75 |B|S|   20750   |B|S| 92.50|  1     │
│  1   | 138.25 |B|S| ⭐ 20800 ⭐|B|S|101.75|  1     │ ← ATM
│  1   | 125.50 |B|S|   20850   |B|S|115.25|  1     │
│  1   | 110.25 |B|S|   20900   |B|S|128.50|  1     │
└─────────────────────────────────────────────────────┘
```

**Left Side (CALLS)**:
- Input box for lot quantity
- LTP (Last Traded Price)
- B (Buy button) and S (Sell button)

**Center**:
- Strike prices
- ATM highlighted in orange

**Right Side (PUTS)**:
- B (Buy button) and S (Sell button)
- LTP (Last Traded Price)
- Input box for lot quantity

---

## Placing Your First Order

### Step 1: Login

Click **"Login to Shoonya"** button in top-right corner.

You should see:
- Loading indicator
- Success message: "Login successful!"
- Button changes to "Logged In" with green indicator

### Step 2: Configure Option Chain

In the control panel:

1. **Symbol**: Enter `NIFTY` (or your preferred symbol)
2. **Expiry**: Enter current month expiry in format `DDMMMYY`
   - Example: `28NOV24` for 28th November 2024
3. **Spot Price**: Enter current NIFTY price
   - Example: `21000`

Press Enter or Tab to update.

The option chain will update with 13 strikes:
- 6 strikes below ATM (20700, 20750, 20800, 20850, 20900, 20950)
- 1 ATM strike (21000) ⭐
- 6 strikes above ATM (21050, 21100, 21150, 21200, 21250, 21300)

### Step 3: Place a TEST Order

⚠️ **Start with 1 lot only!**

**To BUY a Call Option**:

1. Find a strike (e.g., 21100 CE)
2. Check the LTP (last traded price)
3. Set lot quantity to `1`
4. Click the green **B** button

You'll see:
- Processing indicator
- Success message with Order ID
- Order confirmation

**To SELL a Put Option**:

1. Find a strike (e.g., 20900 PE)
2. Check the LTP
3. Set lot quantity to `1`
4. Click the red **S** button

### Step 4: Verify Order

Check your order in:
- Shoonya web platform
- Order book (future feature)
- Terminal logs (backend)

---

## Monitoring Positions

### Real-Time Data

Watch the LTP column:
- Numbers update in real-time
- Green background = active data
- Gray = no data/inactive

### Connection Status

Always monitor status bar:
- ✅ WebSocket: Connected → Good
- ✅ Shoonya: Logged In → Good
- ❌ Either disconnected → Fix before trading

### Backend Logs

Keep an eye on backend terminal:
```
INFO: Order placed successfully: 24112800012345
INFO: WebSocket message received
INFO: Market data updated for 21000CE
```

---

## Building a Ratio Spread

### What is a Ratio Spread?

Buy X options, Sell Y options (where Y > X)

**Example: Call Ratio Spread (1:2)**

1. Buy 1 lot NIFTY 21000 CE
   - Enter `1` in lot box
   - Click **B** (Buy)
   - Note the price paid

2. Sell 2 lots NIFTY 21100 CE
   - Enter `2` in lot box
   - Click **S** (Sell)
   - Note the premium received

**Result**: Limited profit, unlimited risk above upper strike

**Example: Put Ratio Spread (1:2)**

1. Buy 1 lot NIFTY 21000 PE
   - Enter `1` in lot box
   - Click **B**

2. Sell 2 lots NIFTY 20900 PE
   - Enter `2` in lot box
   - Click **S**

**Result**: Limited profit, unlimited risk below lower strike

---

## Best Practices

### 1. Always Start Small

- First order: 1 lot only
- Test all functionality
- Verify orders execute correctly
- Understand the flow

### 2. Check Before Trading

✅ Market is open (9:15 AM - 3:30 PM IST)
✅ Backend is running
✅ Frontend is connected
✅ WebSocket is active
✅ You're logged in
✅ Sufficient funds in account

### 3. Monitor Continuously

- Watch real-time LTP updates
- Check position P&L regularly
- Monitor for disconnections
- Keep terminal logs visible

### 4. Risk Management

- Set maximum loss limits
- Don't trade more than you can lose
- Use stop losses
- Understand your strategy's risk
- Don't average down blindly

### 5. Technical Best Practices

- Restart servers daily
- Clear browser cache weekly
- Update credentials if they change
- Backup your configuration
- Keep logs for record

### 6. Trading Best Practices

- Trade during market hours only
- Avoid first 15 minutes (volatile)
- Avoid last 15 minutes (volatile)
- Don't trade on expiry day without experience
- Square off positions before market close

### 7. Error Handling

If something goes wrong:
1. Don't panic
2. Check connection status
3. Verify login status
4. Check terminal logs
5. Manually verify orders on broker platform
6. Contact broker if needed

---

## Common First-Time Issues

### "Login Failed"

- Double-check `.env` credentials
- Ensure no extra spaces
- Verify account is active
- Check if 2FA is required

### "WebSocket Not Connected"

- Refresh the page
- Check backend is running
- Verify Dhan credentials
- Check firewall settings

### "Order Failed"

- Ensure you're logged in
- Check sufficient balance
- Verify symbol is correct
- Ensure market is open
- Check lot size is valid

### "LTP Shows 0"

- Strike might not be trading
- Market might be closed
- WebSocket not subscribed
- Give it a few seconds

---

## Next Steps

Once comfortable with basic operations:

1. **Read Advanced Documentation**
   - [FEATURES.md](FEATURES.md) - All features
   - [CONFIGURATION.md](CONFIGURATION.md) - Advanced config
   - [API_DOCUMENTATION.md](API_DOCUMENTATION.md) - API reference

2. **Explore Advanced Features**
   - Different order types (limit, stop-loss)
   - Multiple instruments
   - Complex strategies
   - Position management

3. **Consider Production Deployment**
   - Read [DEPLOYMENT.md](DEPLOYMENT.md)
   - Setup HTTPS/WSS
   - Add authentication
   - Implement monitoring

4. **Join Community** (if available)
   - Share strategies
   - Get support
   - Contribute improvements

---

## Quick Reference Card

```
┌─────────────────────────────────────────┐
│          QUICK REFERENCE                │
├─────────────────────────────────────────┤
│ Start Backend:  start_backend.bat/.sh   │
│ Start Frontend: start_frontend.bat/.sh  │
│                                         │
│ Backend URL:  http://localhost:8000    │
│ Frontend URL: http://localhost:3000    │
│ WebSocket:    ws://localhost:8000/ws   │
│                                         │
│ Buy: Green B button                     │
│ Sell: Red S button                      │
│                                         │
│ NIFTY Lot Size: 50                     │
│ Bank NIFTY Lot: 15                     │
├─────────────────────────────────────────┤
│ ⚠️  ALWAYS TEST WITH 1 LOT FIRST       │
└─────────────────────────────────────────┘
```

---

## Support

**Having issues?** Check:
1. [TROUBLESHOOTING.md](TROUBLESHOOTING.md) - Common issues
2. [QUICKSTART.md](QUICKSTART.md) - Quick setup
3. Backend terminal logs
4. Browser console (F12)

**Still stuck?**
- Review all documentation
- Check API credentials
- Verify internet connection
- Test with minimal configuration

---

## Final Checklist

Before going live:

- [ ] Tested with 1 lot successfully
- [ ] Understand the interface completely
- [ ] Know how to monitor positions
- [ ] Set risk limits for yourself
- [ ] Have a trading plan
- [ ] Know how to square off positions
- [ ] Understand your strategy's risks
- [ ] Have sufficient balance in account
- [ ] Tested during market hours
- [ ] Can handle technical issues

---

## Disclaimer

⚠️ **Trading involves substantial risk of loss**

This software is provided as-is for educational purposes. The developers:
- Make no guarantees of profit
- Are not responsible for trading losses
- Recommend proper risk management
- Suggest starting with paper trading
- Advise consulting a financial advisor

**Trade at your own risk!**

---

**Ready to Trade?** 

1. Start backend → `start_backend.bat`
2. Start frontend → `start_frontend.bat`
3. Open browser → `http://localhost:3000`
4. Login → Click login button
5. Set instrument → Symbol, Expiry, Spot
6. Start trading → Enter lots, click B/S

**Happy Trading!** 📈📉

---

*Last Updated: November 2024*

