import logging
from core.settings import AI_PROVIDER
from providers.base_provider import BaseProvider
from providers.local_provider import LocalAIProvider
from providers.gemini_provider import GeminiProvider
from providers.ollama_provider import OllamaProvider

logger = logging.getLogger("ai_service")

# Initialize Provider based on AI_PROVIDER environment setting
if AI_PROVIDER == "gemini":
    logger.info("Initializing Gemini AI Provider (AI_PROVIDER=gemini)...")
    _provider_instance: BaseProvider = GeminiProvider()
elif AI_PROVIDER == "ollama":
    logger.info("Initializing Ollama AI Provider (AI_PROVIDER=ollama)...")
    _provider_instance: BaseProvider = OllamaProvider()
else:
    logger.info("Initializing Local CPU GGUF AI Provider (AI_PROVIDER=local)...")
    _provider_instance: BaseProvider = LocalAIProvider()


def ask_ai(prompt: str) -> str:
    """Delegates prompt generation to the active AI Provider with graceful fallback if needed."""
    try:
        return _provider_instance.generate(prompt)
    except Exception as e:
        logger.warning(f"Primary provider generation error: {e}")
        # If Ollama or Gemini was selected but fails, fall back to Local GGUF if available
        if isinstance(_provider_instance, (OllamaProvider, GeminiProvider)):
            logger.info("Falling back from primary cloud/daemon provider to Local GGUF provider...")
            fallback = LocalAIProvider()
            if fallback.is_configured:
                return fallback.generate(prompt)
        raise e


def get_provider() -> BaseProvider:
    return _provider_instance
