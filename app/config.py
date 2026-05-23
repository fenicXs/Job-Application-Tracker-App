from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str
    SECRET_KEY: str
    N8N_WEBHOOK_URL: str
    API_KEY: str
    RESUME_WEBHOOK_URL: str

    class Config:
        env_file = ".env"

settings = Settings()