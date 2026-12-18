from services.ai_service import ask_ai
from services.prompt_service import create_interaction_prompt


def explain_interaction(request):

    prompt = create_interaction_prompt(request)

    return ask_ai(prompt)
