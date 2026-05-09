from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "AI-Powered Unified Investigation OS"
    API_V1_STR: str = "/api/v1"
    
    MONGO_URL: str = "mongodb://127.0.0.1:27017"
    MONGO_DB: str = "investigation_os"
    
    MINIO_URL: str = "127.0.0.1:9000"
    MINIO_ACCESS_KEY: str = "minioadmin"
    MINIO_SECRET_KEY: str = "minioadmin"
    MINIO_SECURE: bool = False
    
    REDIS_URL: str = "redis://127.0.0.1:6379/0"
    
    SECRET_KEY: str = "super_secret_key_for_jwt_auth_change_in_production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 7 # 7 days
    
    class Config:
        env_file = ".env"

settings = Settings()
