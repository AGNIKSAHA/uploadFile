from pydantic_settings import BaseSettings
from pathlib import Path


class Settings(BaseSettings):
    # App
    APP_NAME: str = "Drive Style Upload Backend"
    ENV: str = "dev"

    # Server
    HOST: str = "0.0.0.0"
    PORT: int = 8000

    # Upload
    BASE_DIR: Path = Path(__file__).resolve().parent
    UPLOAD_DIR: Path = BASE_DIR / "uploads"
    MAX_UPLOAD_SIZE_MB: int = 1024

    # CORS
    FRONTEND_ORIGIN: str = "http://localhost:5175"

    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
settings.UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
