from pydantic import Field
from pydantic_settings import BaseSettings
from dotenv import load_dotenv


load_dotenv()



class Settings(BaseSettings):
    OPENAI_API_KEY: str | None = None
    GEMINI_API_KEY: str | None = None

    MODEL_PROVIDER: str = "simulation"
    MODEL_NAME: str = "gpt-4o-mini"

    # Reject nonsensical values from the environment at start-up rather
    # than failing later inside an LLM call.
    TEMPERATURE: float = Field(default=0.2, ge=0.0, le=2.0)
    MAX_TOKENS: int = Field(default=2000, gt=0)
    TIMEOUT: int = Field(default=30, gt=0)
    MAX_RETRIES: int = Field(default=3, ge=0)

    VECTOR_BACKEND: str = "chroma"

    class Config:
        env_file = ".env"


settings = Settings()
