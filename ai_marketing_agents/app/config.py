from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict


BASE_DIR = Path(__file__).resolve().parents[1]
CONFIG_DIR = BASE_DIR / "config"


class Settings(BaseSettings):
    app_env: str = "dev"
    notion_api_key: str = ""
    google_sheets_credentials_json: str = ""
    storage_base_path: str = "./data"

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()
