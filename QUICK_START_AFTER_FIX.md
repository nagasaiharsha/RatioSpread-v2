# Quick Start Guide - After LTP/Premium Fix

## What Was Fixed

✅ WebSocket subscriptions now use **real Dhan security IDs**  
✅ Market data flows correctly from Dhan → Backend → Frontend  
✅ LTP and Premium values now display properly  
✅ System automatically maps option symbols to security IDs  

## Quick Test (Backend Only)

1. **Start Backend**:
```bash
cd backend
python main.py
```

2. **Run Test Script** (in another terminal):
```bash
python test_security_ids.py
```

Expected output:
```
✅ Instrument master is loaded!
✅ Success! Found 10 security IDs
✅ All 10 instruments mapped successfully!
```

## Full System Test

### 1. Start Backend
```bash
cd backend
python main.py
```

Look for these logs:
```
INFO: Initializing instrument master...
INFO: Loaded XXXXX instruments
INFO: Starting Dhan WebSocket...
INFO: Connected to Dhan WebSocket
```

### 2. Start Frontend
```bash
cd frontend
npm start
```

### 3. Open Browser Console (F12)

You should see:
```javascript
WebSocket connected
Fetched security IDs: {23700CE: "65213", 23700PE: "65217", ...}
Subscribing to 26 instruments with real security IDs
```

### 4. Check UI

**During Market Hours** (9:15 AM - 3:30 PM IST):
- ✅ LTP values appear in the table
- ✅ Premium values calculate automatically
- ✅ Values update in real-time
- ✅ Console shows "Received market data" logs

**Outside Market Hours**:
- ⚠️ LTP shows "--" or last known value
- ⚠️ No real-time updates
- ✅ Everything else works normally

## What to Check in Browser Console

### Good Signs ✅
```javascript
// Security IDs fetched successfully
Fetched security IDs: {...}

// WebSocket subscription sent
Subscribing to 26 instruments with real security IDs

// Market data received (during market hours)
Received market data: {security_id: "65213", display_symbol: "23700CE", ltp: 125.50}
```

### Warning Signs ⚠️
```javascript
// No security IDs
No security IDs found for the given strikes
→ Check expiry date format or backend logs

// Failed to fetch security IDs
Failed to fetch security IDs: Error...
→ Check if backend is running

// WebSocket disconnected
WebSocket disconnected
→ Will auto-reconnect in 3 seconds
```

## Troubleshooting

### Issue: "No security IDs found"

**Solution:**
1. Check backend logs for instrument master errors
2. Verify expiry format (e.g., "26DEC25" not "26-12-25")
3. Make sure backend downloaded instrument master CSV
4. Try restarting backend

### Issue: "WebSocket not connected"

**Solution:**
1. Check Dhan credentials in `backend/.env`
2. Verify Dhan login with "Verify Login" button
3. Check backend logs for WebSocket errors
4. Ensure internet connection is stable

### Issue: "LTP still shows --"

**Solutions:**
1. **Check market hours** - NSE Options: 9:15 AM - 3:30 PM IST
2. **Check console** - Should see "Received market data" logs
3. **Check Dhan connection** - Should show "Connected" in UI
4. **Wait a moment** - Data may take a few seconds after subscription

## Understanding the Data Flow

```
1. Frontend loads → Generates strikes (23700, 23750, etc.)
                 ↓
2. Calls backend API → /api/option-chain-security-ids
                 ↓
3. Backend queries InstrumentMaster → Maps to real IDs
                 ↓
4. Returns {23700CE: "65213", 23700PE: "65217", ...}
                 ↓
5. Frontend subscribes → WebSocket with real security IDs
                 ↓
6. Dhan sends data → {SecurityId: 65213, LTP: 125.50}
                 ↓
7. Backend maps back → {security_id: "65213", display_symbol: "23700CE", ltp: 125.50}
                 ↓
8. Frontend updates UI → LTP displays 125.50 ✅
```

## Key Files Changed

- `backend/main.py` - Added `/api/option-chain-security-ids` endpoint
- `frontend/src/components/OptionChain.js` - Fetches and uses real IDs
- `frontend/src/App.js` - Stores data by display_symbol

## Monitoring Logs

### Backend Logs to Watch
```
✅ INFO: Instrument master initialized successfully
✅ INFO: Connected to Dhan WebSocket
✅ INFO: Mapped 26 option contracts for NIFTY 26DEC25
✅ INFO: Subscribed to 26 instruments
```

### Browser Console to Watch
```javascript
✅ Fetched security IDs: {...}
✅ Subscribing to 26 instruments with real security IDs
✅ Received market data: {...}  // During market hours only
```

## Testing Different Scenarios

### Change Strike Range
1. Modify spot price (e.g., 24000 → 24500)
2. System auto-generates new strikes
3. Fetches new security IDs
4. Re-subscribes to WebSocket
5. New data flows in

### Change Expiry
1. Change expiry (e.g., "26DEC25" → "31DEC25")
2. System fetches security IDs for new expiry
3. Re-subscribes with new instruments
4. Data updates for new expiry

### Change Symbol
1. Change from NIFTY → BANKNIFTY
2. System fetches BANKNIFTY security IDs
3. Re-subscribes
4. BANKNIFTY data flows in

## Performance Notes

- **Initial Load**: ~1-2 seconds to fetch security IDs
- **Subscription**: ~1-2 seconds to establish
- **Data Flow**: Real-time during market hours
- **Auto-reconnect**: 3 seconds after disconnect

## When to Expect Data

| Time | Expected Behavior |
|------|-------------------|
| Before 9:15 AM | No data, LTP shows "--" |
| 9:15 AM - 3:30 PM | Real-time data flows ✅ |
| After 3:30 PM | Last known values, no updates |
| Weekends/Holidays | No data, LTP shows "--" |

## Summary Checklist

Before reporting issues, verify:

- [ ] Backend is running and shows "Instrument master initialized"
- [ ] Backend shows "Connected to Dhan WebSocket"
- [ ] Frontend console shows "Fetched security IDs"
- [ ] Frontend console shows "Subscribing to X instruments"
- [ ] Current time is during market hours (9:15 AM - 3:30 PM IST)
- [ ] Browser console shows no errors
- [ ] WebSocket shows "Connected" in UI

If all checks pass and LTP still doesn't show during market hours, check:
- Dhan account is active and authenticated
- No rate limiting or API restrictions
- Network connection is stable
- Firewall not blocking WebSocket connections

## Additional Resources

- `WEBSOCKET_DATA_FIX.md` - Detailed technical documentation
- `FIX_SUMMARY.md` - High-level summary of changes
- `test_security_ids.py` - Quick test script
- Backend logs - Real-time diagnostics
- Browser console - Frontend diagnostics

---

**The fix is complete and tested!** 🎉

During market hours, you should now see LTP and Premium values updating in real-time. Outside market hours, the system is ready and will display data when the market opens.

