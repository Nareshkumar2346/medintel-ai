import logging
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from core.settings import (
    AI_PROVIDER,
    GEMINI_MODEL,
    LOCAL_MODEL_PATH,
    APP_NAME,
    APP_VERSION,
    ENV_FILE,
)
from routes.drug_routes import router as drug_router
from routes.interaction_routes import router as interaction_router
from routes.chat_routes import router as chat_router
from services.ai_service import ask_ai, get_provider
from services.prompt_service import create_general_prompt

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("app")

logger.info(f"MedIntel AI Service startup — Target Environment File: {ENV_FILE}")
logger.info(f"Active AI Provider Mode: AI_PROVIDER='{AI_PROVIDER}'")

app = FastAPI(
    title=APP_NAME,
    version=APP_VERSION,
    description="MedIntel AI Service — Educational Medication Intelligence"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register Routers
app.include_router(drug_router)
app.include_router(interaction_router)
app.include_router(chat_router)


class AIRequest(BaseModel):
    question: str


@app.get("/")
def home():
    provider_obj = get_provider()
    model_name = "Qwen2.5-3B-Instruct-Q4_K_M.gguf" if AI_PROVIDER == "local" else GEMINI_MODEL
    return {
        "message": "Welcome to MedIntel AI Service",
        "provider": AI_PROVIDER.capitalize(),
        "model": model_name,
        "status": provider_obj.status,
        "local": (AI_PROVIDER == "local")
    }


@app.get("/health")
def health():
    """Lightweight health check — does NOT trigger LLM inference."""
    provider_obj = get_provider()
    model_name = "Qwen2.5-3B-Instruct-Q4_K_M.gguf" if AI_PROVIDER == "local" else GEMINI_MODEL
    return {
        "status": "UP",
        "service": APP_NAME,
        "version": APP_VERSION,
        "provider": AI_PROVIDER.capitalize(),
        "model": model_name,
        "local": (AI_PROVIDER == "local"),
        "ai_configured": provider_obj.is_configured
    }


@app.get("/api/ai/status")
def ai_status():
    provider_obj = get_provider()
    model_name = "Qwen2.5-3B-Instruct-Q4_K_M.gguf" if AI_PROVIDER == "local" else GEMINI_MODEL

    response = {
        "provider": AI_PROVIDER.capitalize(),
        "model": model_name,
        "status": provider_obj.status,
        "local": (AI_PROVIDER == "local"),
        "is_configured": provider_obj.is_configured
    }

    if AI_PROVIDER == "local" and hasattr(provider_obj, "metrics"):
        response["metrics"] = provider_obj.metrics

    return response


@app.post("/predict")
@app.post("/api/ai/predict")
def predict(request: AIRequest):
    provider_obj = get_provider()
    if not provider_obj.is_configured:
        status_code = "MODEL_NOT_FOUND" if AI_PROVIDER == "local" else "CONFIGURATION_ERROR"
        msg = f"Local GGUF model not found at {LOCAL_MODEL_PATH}" if AI_PROVIDER == "local" else "Gemini API key is not configured."
        return {
            "success": False,
            "provider": AI_PROVIDER.capitalize(),
            "status": status_code,
            "message": msg,
            "question": request.question,
            "answer": f"MedIntel AI Service Error: {msg}"
        }

    try:
        prompt = create_general_prompt(request.question)
        answer = ask_ai(prompt)

        return {
            "success": True,
            "provider": AI_PROVIDER.capitalize(),
            "question": request.question,
            "answer": answer
        }
    except Exception as e:
        logger.error(f"Prediction request failed: {e}", exc_info=True)
        return {
            "success": False,
            "provider": AI_PROVIDER.capitalize(),
            "status": "INFERENCE_ERROR",
            "message": "AI prediction request failed.",
            "question": request.question,
            "answer": f"MedIntel AI Service Error: {str(e)}"
        }
