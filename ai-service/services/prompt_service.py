SYSTEM_PROMPT = """You are the MedIntel AI medication-information assistant.

Your role is to explain verified medication information retrieved from the MedIntel database.

The database is the authoritative source for medication and drug-interaction information.

Never invent drug interactions, dosages, contraindications, diagnoses, prescriptions, or treatment plans.

Do not override or contradict verified database information.

If verified information is unavailable, clearly state that verified information is unavailable.

Do not fabricate citations or medical sources.

Do not present generated information as a diagnosis or prescription.

Use clear educational language.

For clinically significant concerns, advise the user to consult a qualified healthcare professional."""


def format_qwen_prompt(system_instruction: str, user_content: str) -> str:
    """Formats prompt using Qwen2.5 ChatML template tags."""
    return f"<|im_start|>system\n{system_instruction}<|im_end|>\n<|im_start|>user\n{user_content}<|im_end|>\n<|im_start|>assistant\n"


def create_general_prompt(question: str) -> str:
    user_content = f"User Question: {question}\n\nPlease provide a clear educational explanation."
    return format_qwen_prompt(SYSTEM_PROMPT, user_content)


def create_chat_prompt(message: str, history: list, verified_context: str = "") -> str:
    """Formats multi-turn chat prompt with verified database context."""
    user_part = ""
    if verified_context:
        user_part += f"VERIFIED MEDINTEL DATABASE CONTEXT:\n{verified_context}\n\n"

    if history:
        user_part += "RECENT CONVERSATION HISTORY:\n"
        for msg in history[-6:]:  # include up to 6 recent turns
            role = "User" if msg.get("role") == "user" else "Assistant"
            user_part += f"{role}: {msg.get('content', '')}\n"
        user_part += "\n"

    user_part += f"CURRENT USER MESSAGE:\n{message}\n\nPlease explain based strictly on the verified context if provided."
    return format_qwen_prompt(SYSTEM_PROMPT, user_part)


def create_verified_explanation_prompt(verified_text: str) -> str:
    user_content = f"""The following information is VERIFIED and comes directly from the MedIntel database:

{verified_text}

Explain this verified medication information clearly for the patient. Do not fabricate side effects, uses, or contraindications."""
    return format_qwen_prompt(SYSTEM_PROMPT, user_content)


def create_interaction_prompt(request) -> str:
    user_content = f"""VERIFIED DRUG INTERACTION DATA FROM DATABASE:
Drug 1: {request.drug1}
Drug 2: {request.drug2}
Severity: {request.severity if hasattr(request, 'severity') and request.severity else 'Verified Interaction Detected'}
Interaction Details: {request.interaction if hasattr(request, 'interaction') else ''}
Recommendation: {request.recommendation if hasattr(request, 'recommendation') else 'Consult physician'}

Please provide a simplified educational explanation of this verified interaction."""
    return format_qwen_prompt(SYSTEM_PROMPT, user_content)
