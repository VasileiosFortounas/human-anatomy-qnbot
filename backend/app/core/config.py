# backend/app/core/config.py
from pydantic_settings import BaseSettings, SettingsConfigDict
from dotenv import load_dotenv

load_dotenv() 

class Settings(BaseSettings):
    """
    Configuration settings now load the GROQ API Key.
    """
    # *** CHANGED FROM openai_api_key ***
    groq_api_key: str 

    model_config = SettingsConfigDict(
        env_file=".env", 
        extra="ignore"
    )

settings = Settings()