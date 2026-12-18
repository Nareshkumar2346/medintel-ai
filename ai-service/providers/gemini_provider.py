import logging
from core.settings import get_gemini_api_key, GEMINI_MODEL
from providers.base_provider import BaseProvider

logger = logging.getLogger("gemini_provider")


class GeminiProvider(BaseProvider):

    def __init__(self):
        self.model_id = GEMINI_MODEL or "gemini-3.8-flash"
        self.client = None
        self.legacy_model = None
        self.use_new_sdk = False
        self._init_client()

    def _init_client(self):
        api_key = get_gemini_api_key()
        key_present = bool(api_key and len(api_key) > 0)
        key_length = len(api_key) if key_present else 0

        logger.info(f"Gemini API configuration check: key_present={key_present}, key_length={key_length}")

        if not key_present:
            self.client = None
            self.legacy_model = None
            return

        try:
            # Try modern google.genai SDK
            from google import genai
            self.client = genai.Client(api_key=api_key)
            self.use_new_sdk = True
            logger.info(f"Gemini Client initialized successfully using google.genai SDK (model: '{self.model_id}').")
        except Exception as e_new:
            try:
                # Fallback to google.generativeai SDK
                import google.generativeai as genai_legacy
                genai_legacy.configure(api_key=api_key)
                self.legacy_model = genai_legacy.GenerativeModel(self.model_id)
                self.use_new_sdk = False
                logger.info(f"Gemini Client initialized successfully using google.generativeai SDK (model: '{self.model_id}').")
            except Exception as e_legacy:
                logger.error(f"Failed to initialize Gemini client: {e_new} | {e_legacy}")

    @property
    def is_configured(self) -> bool:
        api_key = get_gemini_api_key()
        return bool(api_key and len(api_key) > 0)

    @property
    def status(self) -> str:
        if not self.is_configured:
            return "CONFIGURATION_ERROR"
        return "READY"

    def generate(self, prompt: str) -> str:
        api_key = get_gemini_api_key()
        if not api_key:
            raise Exception("Gemini AI Service Error: GEMINI_API_KEY is missing in environment configuration.")

        # Re-initialize if client was created before key was added
        if not self.client and not self.legacy_model:
            self._init_client()

        try:
            if self.use_new_sdk and self.client:
                # Gemini 3.8 Flash compliant generation request
                response = self.client.models.generate_content(
                    model=self.model_id,
                    contents=prompt,
                )
                if response and response.text:
                    return response.text.strip()
            elif self.legacy_model:
                response = self.legacy_model.generate_content(prompt)
                if response and response.text:
                    return response.text.strip()
            return "Gemini AI returned an empty response."
        except Exception as e:
            error_msg = str(e)
            logger.error(f"Gemini API error during generation: {error_msg}")
            # Ensure API key is never exposed in error message
            if api_key and api_key in error_msg:
                error_msg = error_msg.replace(api_key, "[REDACTED]")
            raise Exception(f"Gemini API request failed: {error_msg}")
