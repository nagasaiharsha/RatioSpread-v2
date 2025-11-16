from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    backend_host: str = "0.0.0.0"
    backend_port: int = 8000
    
    # Dhan credentials (required)
    dhan_client_id: str
    dhan_access_token: str
    
    # Shoonya credentials (now optional)
    shoonya_user_id: Optional[str] = None
    shoonya_password: Optional[str] = None
    shoonya_vendor_code: Optional[str] = None
    shoonya_api_key: Optional[str] = None
    shoonya_imei: Optional[str] = None
    shoonya_totp_secret: Optional[str] = None
    
    # Trading defaults
    default_exchange: str = "NFO"
    default_product: str = "MARGIN"


    class Config:
        env_file = "../.env"


settings = Settings()

