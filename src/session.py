import requests
from requests.adapters import HTTPAdapter
from src.config import Settings

settings = Settings()

def create_session() -> requests.Session:
    session = requests.Session()
       
    # Headers base
    session.headers.update({
        "User-Agent": "Mozilla/5.0 (compatible; RPA-Bot/1.0)",
        "Accept": "application/json",
    })
    
    return session