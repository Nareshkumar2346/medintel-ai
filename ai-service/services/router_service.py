from utils.question_classifier import (
    is_drug_question,
    is_interaction_question
)

from services.prompt_service import create_general_prompt
from services.ai_service import ask_ai


def route_question(question):

    prompt = create_general_prompt(question)

    return ask_ai(prompt)
