"""
Quick test script to verify security ID mapping is working
Run this after starting the backend server to verify the fix

Usage:
    python test_security_ids.py [symbol] [expiry] [strikes]
    
Examples:
    python test_security_ids.py
    python test_security_ids.py NIFTY 24NOV25 23700,23750,23800
    python test_security_ids.py BANKNIFTY 27NOV25 51000,51500,52000
"""

import requests
import json
import sys

API_URL = "http://localhost:8000"

def test_option_chain_security_ids(symbol=None, expiry=None, strikes=None):
    """Test the option chain security IDs endpoint"""
    
    print("=" * 60)
    print("Testing Option Chain Security ID Mapping")
    print("=" * 60)
    
    # Use provided parameters or defaults
    if symbol is None:
        symbol = "NIFTY"
    if expiry is None:
        expiry = "26DEC25"
    if strikes is None:
        strikes = "23700,23750,23800,23850,23900"
    
    print(f"\nRequesting security IDs for:")
    print(f"  Symbol: {symbol}")
    print(f"  Expiry: {expiry}")
    print(f"  Strikes: {strikes}")
    print()
    
    try:
        # Make API request
        response = requests.get(
            f"{API_URL}/api/option-chain-security-ids",
            params={
                "symbol": symbol,
                "expiry": expiry,
                "strikes": strikes
            },
            timeout=10
        )
        
        response.raise_for_status()
        data = response.json()
        
        if data.get("status") == "success":
            security_ids = data.get("data", {})
            count = data.get("count", 0)
            
            print(f"✅ Success! Found {count} security IDs\n")
            
            if security_ids:
                print("Security ID Mapping:")
                print("-" * 60)
                print(f"{'Display Symbol':<15} | {'Security ID':<15}")
                print("-" * 60)
                
                for display_symbol, security_id in sorted(security_ids.items()):
                    print(f"{display_symbol:<15} | {security_id:<15}")
                
                print("-" * 60)
                print(f"\n✅ All {count} instruments mapped successfully!")
                
                # Calculate expected count (strikes * 2 for CE and PE)
                strike_count = len(strikes.split(','))
                expected_count = strike_count * 2
                
                if count == expected_count:
                    print(f"✅ Count verification passed ({count}/{expected_count})")
                else:
                    print(f"⚠️  Warning: Expected {expected_count} but got {count}")
                    print("   Some strikes may not have available options")
                
            else:
                print("❌ No security IDs returned!")
                print("   Possible causes:")
                print("   - Instrument master not loaded")
                print("   - Invalid expiry format")
                print("   - Strikes not available for this expiry")
        else:
            print(f"❌ API returned error status: {data}")
            
    except requests.exceptions.ConnectionError:
        print("❌ Connection Error!")
        print("   Make sure the backend server is running:")
        print("   cd backend && python main.py")
        
    except requests.exceptions.Timeout:
        print("❌ Request Timeout!")
        print("   Server took too long to respond")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        print(f"   Full error: {type(e).__name__}")


def test_instrument_master():
    """Test if instrument master is loaded"""
    
    print("\n" + "=" * 60)
    print("Testing Instrument Master Status")
    print("=" * 60 + "\n")
    
    try:
        # Test with a search query
        response = requests.get(
            f"{API_URL}/api/search-instruments",
            params={"keyword": "NIFTY 26", "limit": 5},
            timeout=10
        )
        
        response.raise_for_status()
        data = response.json()
        
        if data.get("status") == "success":
            results = data.get("data", [])
            print(f"✅ Instrument master is loaded!")
            print(f"   Found {len(results)} instruments matching 'NIFTY 26'\n")
            
            if results:
                print("Sample instruments:")
                for inst in results[:3]:
                    print(f"  - {inst.get('symbol')} (ID: {inst.get('security_id')})")
        else:
            print("❌ Instrument master not responding properly")
            
    except Exception as e:
        print(f"⚠️  Could not verify instrument master: {e}")


if __name__ == "__main__":
    print("\n🚀 Starting Security ID Mapping Tests\n")
    
    # Parse command line arguments
    symbol = sys.argv[1] if len(sys.argv) > 1 else None
    expiry = sys.argv[2] if len(sys.argv) > 2 else None
    strikes = sys.argv[3] if len(sys.argv) > 3 else None
    
    if len(sys.argv) > 1:
        print(f"Using command-line arguments: {symbol} {expiry} {strikes}\n")
    else:
        print("Using default test values (provide arguments to customize)\n")
    
    # Test 1: Instrument master
    test_instrument_master()
    
    # Test 2: Option chain security IDs
    test_option_chain_security_ids(symbol, expiry, strikes)
    
    print("\n" + "=" * 60)
    print("Tests completed!")
    print("=" * 60)
    print("\nNext steps:")
    print("1. If tests passed: Start frontend and check browser console")
    print("2. Check WebSocket connection in UI (should show 'Connected')")
    print("3. During market hours, LTP values should populate")
    print("4. Check browser console for 'Received market data' logs")
    print()

