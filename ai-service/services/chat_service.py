import logging
from typing import Dict, List, Any
from core.settings import AI_PROVIDER, LOCAL_CHAT_HISTORY_LIMIT
from services.ai_service import ask_ai, get_provider
from services.prompt_service import create_chat_prompt

logger = logging.getLogger("chat_service")

# In-memory session history store: conversation_id -> List[Dict[str, str]]
_conversation_store: Dict[str, List[Dict[str, str]]] = {}


def get_conversation_history(conversation_id: str) -> List[Dict[str, str]]:
    return _conversation_store.get(conversation_id, [])


def reset_conversation_history(conversation_id: str):
    if conversation_id in _conversation_store:
        _conversation_store[conversation_id] = []
        logger.info(f"Conversation history reset for ID: {conversation_id}")


def process_chat(message: str, conversation_id: str = "default", verified_context: str = "", sources: List[Dict[str, str]] = None) -> Dict[str, Any]:
    """Pipeline for session-aware medication chatbot execution."""
    if not conversation_id:
        conversation_id = "default"

    history = get_conversation_history(conversation_id)

    # Construct prompt with system instructions, verified DB context, and recent history
    prompt = create_chat_prompt(message, history, verified_context)

    # Generate response
    response_text = ask_ai(prompt)

    # Update conversation history
    if conversation_id not in _conversation_store:
        _conversation_store[conversation_id] = []

    _conversation_store[conversation_id].append({"role": "user", "content": message})
    _conversation_store[conversation_id].append({"role": "assistant", "content": response_text})

    # Enforce LOCAL_CHAT_HISTORY_LIMIT
    if len(_conversation_store[conversation_id]) > LOCAL_CHAT_HISTORY_LIMIT * 2:
        _conversation_store[conversation_id] = _conversation_store[conversation_id][-LOCAL_CHAT_HISTORY_LIMIT * 2:]

    provider_obj = get_provider()

    default_sources = [
        {
            "source_type": "medintel_database",
            "source": "MedIntel Verified Medication & DailyMed DDI Dataset"
        }
    ]

    return {
        "success": True,
        "provider": AI_PROVIDER,
        "model": getattr(provider_obj, "metrics", {}).get("model_name", "Local GGUF Model"),
        "status": getattr(provider_obj, "status", "READY"),
        "message": response_text,
        "conversation_id": conversation_id,
        "sources": sources if sources else default_sources,
        "disclaimer": "AI-generated educational information. Consult a qualified healthcare professional for medical advice."
    }
