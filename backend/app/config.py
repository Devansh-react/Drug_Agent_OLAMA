from pydantic import  BaseSettings, Field
from typing import Optional


class Settings(BaseSettings):
    FASTAPI_ENV: str = Field("development")
    SECRET_KEY: str = Field("dummy_secret_key_change_in_prod_sk_12345678901234567890")
    ALGORITHM: str = Field("HS256")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = Field(60)

    POSTGRES_USER: str = Field("chembotuser")
    POSTGRES_PASSWORD: str = Field("dummy_postgres_pass_change_me_12345")
    POSTGRES_DB: str = Field("chembot_db")
    POSTGRES_HOST: str = Field("localhost")
    POSTGRES_PORT: int = Field(5432)

    REDIS_HOST: str = Field("localhost")
    REDIS_PORT: int = Field(6379)
    REDIS_PASSWORD: Optional[str] = None

    CHROMADB_HOST: str = Field("localhost")
    CHROMADB_PORT: int = Field(8000)

    OLLAMA_HOST: str = Field("http://localhost:11434")
    OLLAMA_MODEL: str = Field("qwen")

    GEMINI_API_KEY: Optional[str] = None
    OPENAI_API_KEY: Optional[str] = None

    AWS_ACCESS_KEY_ID: Optional[str] = None
    AWS_SECRET_ACCESS_KEY: Optional[str] = None
    AWS_S3_BUCKET: Optional[str] = None
    AWS_REGION: Optional[str] = None

    LOG_LEVEL: str = Field("INFO")
    SERVER_HOST: str = Field("0.0.0.0")
    SERVER_PORT: int = Field(8000)

    class Config:
        env_file = ".env"


settings = Settings()
