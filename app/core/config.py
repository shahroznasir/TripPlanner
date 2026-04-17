from pydantic import BaseSettings

class Settings(BaseSettings):
    WEATHER_URL: str = "https://api.open-meteo.com"
    
settings = Settings()