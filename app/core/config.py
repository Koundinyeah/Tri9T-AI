from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "AI Engineering Internship Backend"
    API_V1_STR: str = "/api/v1"
    DATABASE_URL: str = "sqlite:///./app.db"
    LLM_API_KEY: str | None = None
    LLM_PROVIDER: str = "gemini" # or openrouter

    class Config:
        env_file = ".env"

settings = Settings()
