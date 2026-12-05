"""Environment-backed application settings."""
from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class Settings:
    telegram_bot_token: str
    max_file_size_mb: int = 45
    download_dir: Path = Path("downloads")
    log_level: str = "INFO"

    @classmethod
    def from_env(cls) -> "Settings":
        token = os.getenv("TELEGRAM_BOT_TOKEN", "").strip()
        if not token:
            raise ValueError("TELEGRAM_BOT_TOKEN is missing. Copy .env.example to .env and set it.")
        max_size = int(os.getenv("MAX_FILE_SIZE_MB", "45"))
        if not 1 <= max_size <= 49:
            raise ValueError("MAX_FILE_SIZE_MB must be between 1 and 49.")
        return cls(
            telegram_bot_token=token,
            max_file_size_mb=max_size,
            download_dir=Path(os.getenv("DOWNLOAD_DIR", "downloads")),
            log_level=os.getenv("LOG_LEVEL", "INFO").upper(),
        )
