"""Configuration module for FUTURE OS.
Loads settings from environment variables and .env file.
"""

import os
from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict

_MCP_DIR = Path(__file__).resolve().parent.parent
_ENV_FILE = _MCP_DIR / ".env"

class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=[str(_ENV_FILE), ".env"],
        env_file_encoding="utf-8",
        extra="ignore"
    )

    ANTHROPIC_API_KEY: str = ""
    NVIDIA_API_KEY: str = ""
    NVIDIA_API_KEYS: str = ""
    NVIDIA_MODEL: str = "deepseek-ai/deepseek-v4.1-flash"
    NVIDIA_ENDPOINT: str = "https://integrate.api.nvidia.com/v1/chat/completions"
    KUZU_DB_PATH: str = str(_MCP_DIR / "asi_graph_db")
    LLM_MODE: str = "nvidia"
    LOG_LEVEL: str = "INFO"

    def get_nvidia_api_keys(self) -> list[str]:
        """Returns a list of unique NVIDIA API keys from config."""
        keys = []
        if self.NVIDIA_API_KEYS:
            for k in self.NVIDIA_API_KEYS.replace(";", ",").split(","):
                k_clean = k.strip()
                if k_clean and k_clean not in keys:
                    keys.append(k_clean)
        if self.NVIDIA_API_KEY:
            k_clean = self.NVIDIA_API_KEY.strip()
            if k_clean and k_clean not in keys:
                keys.append(k_clean)
        return keys

settings = Settings()
