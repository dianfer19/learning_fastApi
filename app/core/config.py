from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        case_sensitive=False,  # <- acepta DATABASE_URL o database_url
    )

    app_name: str = "Practica FastAPI"
    app_version: str = "0.3.0"
    env: str = "dev"
    database_url: str = "sqlite:///./db.sqlite3"

settings = Settings()
