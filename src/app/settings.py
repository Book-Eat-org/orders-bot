import os
from functools import cache as cache_func

from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    BOT: str = os.environ.get('BOT_API_TOKEN')
    EXTERNAL_API_URL: str = os.environ.get('EXTERNAL_API_URL')
    EXTERNAL_API_CHECK_ACCESS: str = os.environ.get('EXTERNAL_API_CHECK_ACCESS')
    PROXY_URL: str = os.environ.get("PROXY_URL", "")
    BACKEND_LOGIN: str = os.environ.get('BACKEND_LOGIN')
    BACKEND_PASSWORD: str = os.environ.get('BACKEND_PASSWORD')
    BACKEND_AUTH_REFRESH_SECONDS: int = 23 * 60 * 60
    BACKEND_AUTH_COOKIE_NAME: str = "__Host-cookie-jwt"
    BACKEND_AUTH_RETRY_SECONDS: int = 60
    BACKEND_REQUEST_TIMEOUT_SECONDS: int = 30

@cache_func
def get_settings() -> Settings:
    return Settings()


settings = get_settings()