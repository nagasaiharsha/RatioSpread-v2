from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    backend_host: str = "0.0.0.0"
    backend_port: int = 8000
    dhan_client_id: str
    dhan_access_token: str
    shoonya_user_id: str
    shoonya_password: str
    shoonya_vendor_code: str
    shoonya_api_key: str
    shoonya_imei: str
    default_exchange: str
    default_product: str


    class Config:
        env_file = "../.env"


settings = Settings()

