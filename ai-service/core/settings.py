import os
import logging
from pathlib import Path
from dotenv import load_dotenv

logger = logging.getLogger("settings")

# Base directory for ai-service project (C:\Naresh\PERSONAL\WORK\MedIntel\ai-service)
BASE_DIR = Path(__file__).resolve().parent.parent
ENV_FILE = BASE_DIR / ".env"

# Explicit loading of .env using absolute path
if ENV_FILE.exists() and ENV_FILE.is_file():
    load_dotenv(dotenv_path=ENV_FILE, override=True)
else:
    # Fallback to parent directory or working directory if .env is there
    parent_env = BASE_DIR.parent / ".env"
    if parent_env.exists() and parent_env.is_file():
        load_dotenv(dotenv_path=parent_env, override=True)
    else:
        load_dotenv(override=True)


def get_gemini_api_key() -> str:
    """Reads GEMINI_API_KEY or supported fallback environment variable names."""
    key = (
        os.getenv("GEMINI_API_KEY")
        or os.getenv("GOOGLE_API_KEY")
        or os.getenv("GOOGLE_GEMINI_API_KEY")
        or os.getenv("GEMINI_KEY")
        or os.getenv("api_key")
        or ""
    ).strip()

    if (key.startswith('"') and key.endswith('"')) or (key.startswith("'") and key.endswith("'")):
        key = key[1:-1].strip()

    return key


# AI Provider Settings
AI_PROVIDER = os.getenv("AI_PROVIDER", "local").strip().lower()

# Gemini Settings (Optional when AI_PROVIDER=gemini)
GEMINI_API_KEY = get_gemini_api_key()
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-3.8-flash").strip()

# Local Model Settings
rel_path = os.getenv("LOCAL_MODEL_PATH", "./models/local/model.gguf").strip()
if Path(rel_path).is_absolute():
    LOCAL_MODEL_PATH = Path(rel_path)
else:
    LOCAL_MODEL_PATH = (BASE_DIR / rel_path).resolve()

LOCAL_MODEL_CONTEXT_SIZE = int(os.getenv("LOCAL_MODEL_CONTEXT_SIZE", "4096"))
LOCAL_MODEL_THREADS = int(os.getenv("LOCAL_MODEL_THREADS", "6"))
LOCAL_MODEL_MAX_TOKENS = int(os.getenv("LOCAL_MODEL_MAX_TOKENS", "512"))
LOCAL_CHAT_HISTORY_LIMIT = int(os.getenv("LOCAL_CHAT_HISTORY_LIMIT", "10"))

# Application Settings
APP_NAME = "MedIntel AI Service"
APP_VERSION = "3.0.0"
