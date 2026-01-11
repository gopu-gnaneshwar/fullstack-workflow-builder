from pydantic_settings import BaseSettings
from pydantic import Field


class Settings(BaseSettings):
    # App
    APP_NAME: str = "Workflow Builder Backend"
    APP_VERSION: str = "0.1.0"

    # Database
    DATABASE_URL: str = Field(..., env="DATABASE_URL")

    # API Keys
    OPENAI_API_KEY: str | None = None
    GEMINI_API_KEY: str | None = None
    SERPAPI_API_KEY: str | None = None

    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
