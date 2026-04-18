from pydantic_settings import BaseSettings
from pathlib import Path

class Settings(BaseSettings):
    TARGET_URL: str
    LINKEDIN_USERNAME: str
    LINKEDIN_PASSWORD: str
    MAX_RETRIES: int = 3
    TIMEOUT: int = 30
    LOG_LEVEL: str = "INFO"
    HEADLESS: bool = False
    POSITION: str = "Desenvolvedor RPA"
    class Config:
        env_file = Path(__file__).resolve().parent.parent / ".env"
        env_file_encoding = "utf-8"