from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env")

    app_name: str = "booking api"
    environment: str = "dev"
    database_url: str = "sqlite:///./booking.db"


settings = Settings()
