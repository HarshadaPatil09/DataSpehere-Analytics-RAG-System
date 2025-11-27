from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):

    DATABASE_URL: str

    SECRET_KEY: str
    ALGORITHM: str
    ACCESS_TOKEN_EXPIRE_MINUTES: int
    SENTENCE_TRANSFORMER_MODEL: str 
    EMBEDDING_BATCH_SIZE: int = 32
    EMBEDDING_DIM: int = 384
    GROQ_API_KEY: str | None = None
    GEMINI_API_KEY: str | None = None
    GROQ_TIMEOUT_SECONDS: int = 30
    GROQ_API_URL: str 
    UPLOAD_DIR: str 
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="allow"
    )


settings = Settings()
