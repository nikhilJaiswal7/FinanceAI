from pydantic_settings import BaseSettings
from typing import List
import logging

class Settings(BaseSettings):
    # App
    app_name: str = "AI Finance Agent"
    app_version: str = "1.0.0"
    debug: bool = False
    environment: str = "production"
    
    # API
    api_v1_str: str = "/api/v1"
    
    # Database
    database_url: str
    database_echo: bool = False
    
    # Redis
    redis_url: str = "redis://localhost:6379/0"
    
    # JWT
    secret_key: str
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30
    
    # OpenAI
    # AI
    openai_api_key: str = ""
    openai_model: str = "gpt-4"
    google_api_key: str = ""
    gemini_model: str = "gemini-1.5-flash"

    # ChromaDB
    chroma_db_path: str = "./data/chroma_db"
    
    # CORS
    cors_origins: List[str] = ["http://localhost:4000", "http://localhost:8000"]
    
    # Logging
    log_level: str = "INFO"
    log_file: str = "logs/app.log"
    
    # Email
    smtp_server: str = "smtp.gmail.com"
    smtp_port: int = 587
    smtp_user: str = ""
    smtp_password: str = ""
    
    # Frontend
    frontend_url: str = "http://localhost:4000"
    
    # AI Agent
    max_agent_iterations: int = 10
    agent_timeout: int = 30
    chunk_size: int = 1000
    overlap: int = 100
    
    class Config:
        env_file = ".env"
        case_sensitive = False

settings = Settings()

# Configure logging
logging.basicConfig(
    level=settings.log_level,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(settings.log_file),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)
