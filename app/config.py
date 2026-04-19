from pydantic_settings import BaseSettings
from functools import lru_cache
import os
from pathlib import Path


class Settings(BaseSettings):
    # Gmail
    gmail_credentials_path: str = "credentials.json"
    gmail_token_path: str = "token.json"
    gmail_check_interval: int = 60
    
    # Slack
    slack_bot_token: str
    slack_channel_id: str
    
    # API
    api_host: str = "0.0.0.0"
    api_port: int = 8000
    
    class Config:
        # Docker와 로컬 모두 지원
        env_file_path = Path(__file__).parent.parent / ".env"
        env_file = str(env_file_path) if env_file_path.exists() else ".env"
        env_file_encoding = 'utf-8'
        # 환경 변수가 .env 파일보다 우선
        case_sensitive = False


@lru_cache()
def get_settings():
    return Settings()

