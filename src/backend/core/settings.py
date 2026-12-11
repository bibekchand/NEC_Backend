from functools import lru_cache
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

# Resolve .env relative to this file (src/backend/.env) so it loads regardless
# of the current working directory the app is launched from.
ENV_FILE = Path(__file__).resolve().parents[1] / ".env"


class Settings(BaseSettings):
    db_url: str
    secret_key: str
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 1440  # 1 day
    model_config = SettingsConfigDict(env_file=ENV_FILE)


@lru_cache
def get_settings():
    return Settings()
