# core/settings.py

import os
from dotenv import load_dotenv
from dataclasses import dataclass

load_dotenv()

@dataclass
class Settings:
    EMBEDDING_MODEL: str = "sentence-transformers/all-MiniLM-L6-v2"

    # llm models:
    # "mistralai/Mistral-7B-Instruct-v0.2"
    # "microsoft/phi-2"

    LLM_MODEL: str = "mistralai/Mistral-7B-Instruct-v0.2"
    HF_TOKEN: str | None = os.getenv("HF_TOKEN")
    DATABASE_PATH: str = "reborn.db"
    CHUNK_SIZE: int = 800
    CHUNK_OVERLAP: int = 100

settings = Settings()