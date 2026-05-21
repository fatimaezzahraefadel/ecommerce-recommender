from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Optional


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        case_sensitive=False,
        extra="ignore"
    )
    
    environment: str = "development"
    debug: bool = True
    
    api_host: str = "0.0.0.0"
    api_port: int = 8000
    secret_key: Optional[str] = None
    
    postgres_host: str = "localhost"
    postgres_port: int = 5435
    postgres_user: str = "recommender"
    postgres_password: str = "recommender123"
    postgres_db: str = "ecommerce_recommender"
    
    redis_host: str = "localhost"
    redis_port: int = 6379
    redis_db: int = 0
    
    anthropic_api_key: Optional[str] = None
    
    embedding_model: str = "all-MiniLM-L6-v2"
    
    @property
    def database_url(self) -> str:
        return f"postgresql://{self.postgres_user}:{self.postgres_password}@{self.postgres_host}:{self.postgres_port}/{self.postgres_db}"
    
    @property
    def redis_url(self) -> str:
        return f"redis://{self.redis_host}:{self.redis_port}/{self.redis_db}"



settings = Settings()
