from pydantic_settings import BaseSettings
from pydantic import Field
import os

class Settings(BaseSettings):
    PROJECT_NAME: str = "SYNAPSE_FRAMEWORK"
    VERSION: str = "1.0.0"
    
    gemini_api_key: str = Field(..., env="GEMINI_API_KEY")
    
    @property
    def API_KEY(self):
        return self.gemini_api_key

    # Trocando para a versão v1 estável e modelo pro
    MODEL_NAME: str = "gemini-1.5-pro"

    class Config:
        env_file = ".env"
        case_sensitive = False

settings = Settings()
