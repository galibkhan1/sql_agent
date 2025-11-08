"""Configuration settings for the database agent."""
import os
from typing import Optional
from dotenv import load_dotenv

load_dotenv()


class Config:
    """Application configuration."""
    
    # Database settings
    DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite:///example.db")
    DATABASE_TYPE: str = os.getenv("DATABASE_TYPE", "sqlite")
    
    # OpenAI settings
    OPENAI_API_KEY: Optional[str] = os.getenv("OPENAI_API_KEY")
    OPENAI_MODEL: str = os.getenv("OPENAI_MODEL", "gpt-4")
    
    # Agent settings
    MAX_RETRIES: int = 3
    QUERY_TIMEOUT: int = 30  # seconds

