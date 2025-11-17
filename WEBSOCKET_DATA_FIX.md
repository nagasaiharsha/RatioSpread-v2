# WebSocket Market Data Fix - LTP and Premium Display

## Problem Summary

The LTP (Last Traded Price) and Premium values were not showing in the option chain because:

1. **Invalid Security IDs**: Frontend was subscribing with placeholder SecurityIds like `"23700CE"` instead of real Dhan security IDs
2. **No Instrument Mapping**: The system wasn't using the InstrumentMaster to get actual security IDs
3. **Key Mismatch**: Even if data arrived, the frontend couldn't match it because keys didn't align

## Solution Implemented

### 1. Backend Changes (main.py)

#### Added Security ID Mapping
- Added `security_id_to_display` dictionary to map Dhan security IDs to display symbols
- Updated `handle_dhan_data()` to broadcast data with both security_id and display_symbol
- Cache is now updated with both keys for flexible lookup

#### New API Endpoint
Created `/api/option-chain-security-ids` endpoint that:
- Takes symbol, expiry, and strikes as parameters
- Uses InstrumentMaster to fetch real Dhan security IDs
- Returns mapping like: `{"23700CE": "52175", "23700PE": "52176"}`
- Updates the global reverse mapping for data broadcasting

Example usage:
```
GET /api/option-chain-security-ids?symbol=NIFTY&expiry=26DEC25&strikes=23700,23750,23800
```

### 2. Frontend Changes (OptionChain.js)

#### Fetch Real Security IDs
Modified `generateStrikes()` to:
1. Generate strike list based on spot price
2. Call backend API to fetch real security IDs for all strikes
3. Subscribe to WebSocket with actual Dhan security IDs
4. Store the mapping for reference

#### Added Loading Indicator
- Shows when fetching security IDs from backend
- Provides user feedback during instrument lookup

#### Dependency Management
- Re-fetches security IDs when symbol, expiry, or spot price changes
- Ensures data subscriptions stay current

### 3. Frontend Changes (App.js)

#### Updated WebSocket Handler
- Stores market data by `display_symbol` (e.g., "23700CE")
- Falls back to `security_id` if display_symbol not available
- Enhanced console logging for debugging

## Data Flow

### Before Fix (BROKEN)
```
Frontend → Subscribe with "23700CE" (fake ID)
Dhan WebSocket → Receives subscription but no data (invalid ID)
No LTP/Premium displayed ❌
```

### After Fix (WORKING)
```
1. Frontend → GET /api/option-chain-security-ids
2. Backend → InstrumentMaster lookup → Returns real IDs
   Example: {"23700CE": "52175", "23700PE": "52176"}
3. Backend → Updates security_id_to_display mapping
4. Frontend → Subscribe via WebSocket with real IDs (52175, 52176)
5. Dhan WebSocket → Receives data for valid security IDs
6. Backend → Maps security_id back to display_symbol
7. Backend → Broadcasts: {security_id: "52175", display_symbol: "23700CE", ltp: 125.50}
8. Frontend → Updates UI with marketData["23700CE"] = {ltp: 125.50}
9. LTP/Premium displayed ✅
```

## Testing the Fix

### 1. Check Backend Logs
When you start the backend, you should see:
```
INFO: Initializing instrument master...
INFO: Loaded XXXXX instruments
```

### 2. Open Browser Console
You should see:
```
Fetched security IDs: {23700CE: "52175", 23700PE: "52176", ...}
Subscribing to 26 instruments with real security IDs
```

### 3. Check WebSocket Data
When market is open, you should see:
```
Received market data: {security_id: "52175", display_symbol: "23700CE", ltp: 125.50}
```

### 4. Verify UI
- LTP values should appear in the LTP columns
- Premium values should calculate and display for OTM options
- Values should update in real-time

## Common Issues & Solutions

### Issue 1: No Security IDs Found
**Symptom**: Console shows "No security IDs found for the given strikes"

**Cause**: Instrument master not loaded or wrong expiry format

**Solution**:
- Check backend logs for "Instrument master initialized successfully"
- Verify expiry format matches Dhan's format (e.g., "26DEC25" or "26-Dec-2024")
- Try downloading fresh instrument master: the system auto-downloads daily

### Issue 2: WebSocket Not Connected
**Symptom**: Frontend shows "WebSocket: Connected" but no data

**Cause**: Dhan WebSocket not authenticated or not running

**Solution**:
- Verify Dhan credentials in `backend/.env`
- Check backend logs for "Connected to Dhan WebSocket"
- Ensure you're logged in (click "Verify Login" button)

### Issue 3: Data Coming But Not Displaying
**Symptom**: Console shows "Received market data" but LTP still shows "--"

**Cause**: Key mismatch between marketData and OptionRow lookup

**Solution**:
- This fix should resolve it
- Check that `display_symbol` is present in received data
- Verify OptionChain.js is looking up `marketData["{strike}CE"]`

## Expiry Format Reference

The system supports multiple expiry formats:
- **Frontend**: `26DEC25`, `26-DEC-25`, `26DEC2025`
- **Dhan Format**: `26-Dec-2024`, `NIFTY 26-Dec-2024 23700 CE`

The InstrumentMaster automatically handles format conversion.

## Market Hours

Remember: Real-time data only flows during market hours:
- **NSE Options**: Monday-Friday, 9:15 AM - 3:30 PM IST
- Outside market hours, LTP will remain at last known value or "--"

## Files Modified

1. `backend/main.py` - Added API endpoint, updated data handler
2. `backend/instrument_master.py` - Already existed, now being utilized
3. `frontend/src/components/OptionChain.js` - Fetch and use real security IDs
4. `frontend/src/components/OptionChain.css` - Added loading indicator styles
5. `frontend/src/App.js` - Updated WebSocket message handler

## Next Steps

1. **Test During Market Hours**: The real test is when market is open
2. **Monitor Console Logs**: Watch for any errors or missing mappings
3. **Check Multiple Expiries**: Test with different expiry dates
4. **Verify All Strikes**: Ensure all strikes get security IDs

## Debug Commands

```bash
# Check if instrument master file exists
ls backend/dhan_instruments_cache.csv

# Check backend logs
# Should see instrument count and WebSocket connection

# Check frontend console
# Should see security ID mappings and market data

# Test API directly
curl "http://localhost:8000/api/option-chain-security-ids?symbol=NIFTY&expiry=26DEC25&strikes=23700,23750,23800"
```

## Summary

The fix ensures that:
✅ Real Dhan security IDs are fetched from InstrumentMaster
✅ WebSocket subscriptions use valid security IDs
✅ Backend maps security IDs back to display symbols
✅ Frontend receives and displays LTP/Premium correctly
✅ System handles symbol/expiry/strike changes dynamically

The root cause was using placeholder security IDs instead of real ones. The InstrumentMaster class was already in place but wasn't being used. This fix properly integrates it into the data flow.

