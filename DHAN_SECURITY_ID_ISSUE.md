# Dhan Security ID Issue - Important!

## Current Issue

The order placement is failing with error **"DH-906: Invalid SecurityId"** because:

### The Problem

- **What frontend sends**: Symbol strings like `"NIFTY28NOV2421000CE"`
- **What Dhan expects**: Numeric security IDs like `52175`

### Why This Happens

Dhan's API uses numeric instrument tokens (Security IDs) to identify trading instruments, not human-readable symbol names.

## Solutions

### Option 1: Quick Test with Real Security ID

To test if orders work, manually find a security ID and place a test order.

**Steps:**
1. Download Dhan's instrument master file: https://images.dhan.co/api-data/api-scrip-master.csv
2. Open it in Excel or text editor
3. Search for your desired instrument (e.g., "NIFTY" + expiry + strike + "CE"/"PE")
4. Note the `SEM_SMST_SECURITY_ID` column value (this is the numeric ID)
5. Use this numeric ID when placing orders

**Example:**
```csv
SEM_SMST_SECURITY_ID,SEM_TRADING_SYMBOL,SEM_INSTRUMENT_NAME
52175,NIFTY 28-Nov-2024 21000 CE,NIFTY
52176,NIFTY 28-Nov-2024 21000 PE,NIFTY
```

### Option 2: Implement Instrument Master Lookup (Proper Solution)

I'll implement this for you if you need it. This involves:

1. **Downloading the instrument master CSV** from Dhan
2. **Parsing and caching** it in memory
3. **Creating a lookup function** that maps symbols to security IDs
4. **Auto-updating** the cache daily

Would you like me to implement this?

## Temporary Workaround

For testing purposes, you can:

1. **Modify the frontend** to use numeric security IDs directly
2. **Or**, find security IDs manually and hardcode a few for testing

## Example: Finding a Security ID

Let's say you want to trade **NIFTY 28-Nov-2024 21000 CE**:

1. Download: https://images.dhan.co/api-data/api-scrip-master.csv
2. Search for: `NIFTY 28-Nov-2024 21000 CE` or `NIFTY28NOV2421000CE`
3. Note the security ID (e.g., `52175`)
4. Use `52175` as the `tradingsymbol` parameter

## Next Steps

1. ✅ Authentication is working
2. ✅ Order placement code is working
3. ❌ **Need to implement symbol → security ID mapping**

Let me know if you'd like me to implement the automatic instrument master lookup!

