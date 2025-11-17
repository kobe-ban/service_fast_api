"""
Application Settings
"""
from pydantic import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """Application configuration settings"""
    
    # Database
    DB_HOST: str = "localhost"
    DB_PORT: int = 5432
    DB_USER: str = "postgres"
    DB_PASSWORD: str = ""
    DB_NAME: str = "mydb"
    
    # Server
    PORT: int = 8000
    HOST: str = "0.0.0.0"
    RELOAD: bool = True
    
    # API
    API_V1_PREFIX: str = "/api"
    PROJECT_NAME: str = "FastAPI Database Service"
    VERSION: str = "1.0.0"
    DESCRIPTION: str = "FastAPI service สำหรับดึงข้อมูลจาก PostgreSQL Database"
    
    # Authentication
    API_TOKEN: str = "your-secret-token-here"
    
    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
