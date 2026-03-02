from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "Doc RAG API"
    API_V1_STR: str = "/api/v1"
    
    # DB & Queue settings
    DATABASE_URL: str = "sqlite:///./test.db"
    RABBITMQ_URL: str = "amqp://guest:guest@localhost:5672//"
    REDIS_URL: str = "redis://localhost:6379/0"

    class Config:
        env_file = ".env"

settings = Settings()
