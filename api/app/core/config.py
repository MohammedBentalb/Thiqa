from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


ROOT = Path(__file__).resolve().parents[3]
API_ROOT = Path(__file__).resolve().parents[2]

LOG_DIR_PATH = API_ROOT / 'logs'
MAX_ERROR_FILE_LOOG_FILE_BYTES = 5000000000

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file= ROOT / ".env", extra='ignore')
    database_url : str

settings = Settings()