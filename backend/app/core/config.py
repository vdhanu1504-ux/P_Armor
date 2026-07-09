from pydantic import BaseSettings

class Settings(BaseSettings):
    app_name: str = "Industrial Telemetry AI Platform"
    environment: str = "development"
    database_url: str = "sqlite:///./telemetry.db"
    secret_key: str = "change-this-secret"
    access_token_expire_minutes: int = 1440
    cors_origins: str = "http://localhost:5173,http://127.0.0.1:5173"

    class Config:
        env_file = ".env"
        extra = "ignore"

settings = Settings()