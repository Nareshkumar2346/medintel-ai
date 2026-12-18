import json
import logging
import urllib.request
import urllib.error
from typing import Dict, Any, Optional
from providers.base_provider import BaseProvider

logger = logging.getLogger("ollama_provider")

DEFAULT_OLLAMA_URL = "http://localhost:11434/api/generate"
DEFAULT_OLLAMA_MODEL = "qwen2.5:3b"


class OllamaProvider(BaseProvider):

    def __init__(self, base_url: str = DEFAULT_OLLAMA_URL, model: str = DEFAULT_OLLAMA_MODEL):
        self.base_url = base_url
        self.model = model
        self.metrics: Dict[str, Any] = {
            "model_name": f"Ollama ({self.model})",
            "provider": "Ollama",
        }

    @property
    def is_configured(self) -> bool:
        # Check if Ollama endpoint responds
        try:
            req = urllib.request.Request("http://localhost:11434/api/tags")
            with urllib.request.urlopen(req, timeout=2.0) as resp:
                return resp.status == 200
        except Exception:
            return False

    @property
    def status(self) -> str:
        return "READY" if self.is_configured else "OLLAMA_OFFLINE"

    def generate(self, prompt: str) -> str:
        payload = json.dumps({
            "model": self.model,
            "prompt": prompt,
            "stream": False,
            "options": {
                "temperature": 0.2,
                "top_p": 0.9,
            }
        }).encode("utf-8")

        req = urllib.request.Request(
            self.base_url,
            data=payload,
            headers={"Content-Type": "application/json"}
        )

        try:
            with urllib.request.urlopen(req, timeout=30.0) as resp:
                data = json.loads(resp.read().decode("utf-8"))
                return data.get("response", "").strip()
        except urllib.error.URLError as e:
            logger.warning(f"Ollama connection error: {e}")
            raise Exception(f"Ollama server not reachable at {self.base_url}: {e}")
        except Exception as e:
            logger.error(f"Ollama inference error: {e}")
            raise Exception(f"Ollama inference failed: {e}")
