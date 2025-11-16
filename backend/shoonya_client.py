import hashlib
import requests
import json
import logging
import pyotp
from typing import Optional, Dict, Any
from config import settings

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class ShoonyaClient:
    """Client for Shoonya API integration"""
    
    BASE_URL = "https://api.shoonya.com/NorenWClientTP"
    
    def __init__(self):
        self.session_token: Optional[str] = None
        self.user_id = settings.shoonya_user_id
        self.password = settings.shoonya_password
        self.vendor_code = settings.shoonya_vendor_code
        self.api_key = settings.shoonya_api_key
        self.imei = settings.shoonya_imei
        self.totp_secret = settings.shoonya_totp_secret
        
    def _make_request(self, endpoint: str, payload: Dict[str, Any]) -> Dict[str, Any]:
        """Make HTTP request to Shoonya API"""
        url = f"{self.BASE_URL}/{endpoint}"
        
        try:
            response = requests.post(url, data=payload)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            logger.error(f"API request failed: {e}")
            return {"stat": "Not_Ok", "emsg": str(e)}
    
    def login(self) -> Dict[str, Any]:
        """Login to Shoonya API"""
        # Generate password hash
        pwd_hash = hashlib.sha256(self.password.encode()).hexdigest()
        app_key_hash = f"{self.user_id}|{self.api_key}"
        app_key = hashlib.sha256(app_key_hash.encode()).hexdigest()
        
        # Generate TOTP
        try:
            totp = pyotp.TOTP(self.totp_secret).now()
        except Exception as e:
            logger.error(f"Failed to generate TOTP: {e}")
            return {"stat": "Not_Ok", "emsg": "Invalid TOTP secret"}

        payload = {
            "source": "API",
            "apkversion": "1.0.0",
            "uid": self.user_id,
            "pwd": pwd_hash,
            "factor2": totp,
            "vc": self.vendor_code,
            "appkey": app_key,
            "imei": self.imei
        }
        
        response = self._make_request("QuickAuth", payload)
        
        if response.get("stat") == "Ok":
            self.session_token = response.get("susertoken")
            logger.info("Successfully logged in to Shoonya")
        else:
            logger.error(f"Login failed: {response.get('emsg')}")
            
        return response
    
    def place_order(
        self,
        exchange: str,
        tradingsymbol: str,
        transaction_type: str,  # B or S
        quantity: int,
        price: float = 0,
        product: str = "NRML",
        order_type: str = "MKT",
        retention: str = "DAY",
        remarks: str = ""
    ) -> Dict[str, Any]:
        """Place an order"""
        
        if not self.session_token:
            return {"stat": "Not_Ok", "emsg": "Not logged in. Please login first."}
        
        payload = {
            "uid": self.user_id,
            "actid": self.user_id,
            "exch": exchange,
            "tsym": tradingsymbol,
            "qty": str(quantity),
            "dscqty": "0",
            "prc": str(price),
            "trgprc": "0",
            "prd": product,
            "trantype": transaction_type,
            "prctyp": order_type,
            "ret": retention,
            "remarks": remarks,
            "ordersource": "API",
            "jKey": self.session_token
        }
        
        response = self._make_request("PlaceOrder", payload)
        
        if response.get("stat") == "Ok":
            logger.info(f"Order placed successfully: {response.get('norenordno')}")
        else:
            logger.error(f"Order placement failed: {response.get('emsg')}")
            
        return response
    
    def get_order_book(self) -> Dict[str, Any]:
        """Get order book"""
        
        if not self.session_token:
            return {"stat": "Not_Ok", "emsg": "Not logged in"}
        
        payload = {
            "uid": self.user_id,
            "jKey": self.session_token
        }
        
        return self._make_request("OrderBook", payload)
    
    def get_positions(self) -> Dict[str, Any]:
        """Get current positions"""
        
        if not self.session_token:
            return {"stat": "Not_Ok", "emsg": "Not logged in"}
        
        payload = {
            "uid": self.user_id,
            "actid": self.user_id,
            "jKey": self.session_token
        }
        
        return self._make_request("PositionBook", payload)
    
    def cancel_order(self, order_number: str) -> Dict[str, Any]:
        """Cancel an order"""
        
        if not self.session_token:
            return {"stat": "Not_Ok", "emsg": "Not logged in"}
        
        payload = {
            "uid": self.user_id,
            "norenordno": order_number,
            "jKey": self.session_token
        }
        
        return self._make_request("CancelOrder", payload)
    
    def modify_order(
        self,
        order_number: str,
        exchange: str,
        tradingsymbol: str,
        quantity: int,
        price: float,
        order_type: str = "MKT"
    ) -> Dict[str, Any]:
        """Modify an existing order"""
        
        if not self.session_token:
            return {"stat": "Not_Ok", "emsg": "Not logged in"}
        
        payload = {
            "uid": self.user_id,
            "norenordno": order_number,
            "exch": exchange,
            "tsym": tradingsymbol,
            "qty": str(quantity),
            "prc": str(price),
            "prctyp": order_type,
            "jKey": self.session_token
        }
        
        return self._make_request("ModifyOrder", payload)


# Global instance
shoonya_client = ShoonyaClient()

