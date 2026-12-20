from pydantic_settings import BaseSettings , SettingsConfigDict

class Settings(BaseSettings):
    APP_NAME : str = "YouLogix"
    APP_ENV : str = "development"
    DEBUG : bool
    API_V1_PREFIX : str = "/app/v1"

    CORS_ORIGINS : list[str] = ["http://localhost:3000"]

    DATABASE_URL : str

    SECRET_KEY : str
    ALGORITHM : str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES : int

    AI_API_URL : str
    AI_API_KEY : str
    AI_MODEL_NAME : str

    AI_API_TIMEOUT : int

    LOG_LEVEL : str

    DEFAULT_PAGE_SIZE : int
    MAX_PAGE_SIZE : int

    model_config = SettingsConfigDict(
        env_file = ".env",
        env_file_encoding = "utf-8",
        extra="ignore"
    )

settings = Settings()