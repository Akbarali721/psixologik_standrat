from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    APP_NAME: str = "Psixologik Mini Test"
    DB_URL: str = "sqlite:///./app.db"

    # v2 dagi config
    model_config = SettingsConfigDict(env_file=".env")

settings = Settings()
