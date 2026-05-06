from pydantic_settings import BaseSettings
from typing import ClassVar
import os


class Settings(BaseSettings):
    database_dir: ClassVar[str] = os.path.join(os.path.dirname(__file__), "database")
    database_url: str = f"sqlite+aiosqlite:///{os.path.join(os.path.dirname(__file__), 'database', 'tasks.db')}"
    debug: bool = False
    api_title: str = "Task Manager API"


settings = Settings()