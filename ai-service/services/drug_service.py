from services.ai_service import ask_ai
from services.formatter_service import format_verified_drug
from services.prompt_service import create_verified_explanation_prompt


def explain_drug(drug):

    # Convert verified database object into formatted text
    verified_text = format_verified_drug(drug)

    # Create a strict AI prompt using only verified data
    prompt = create_verified_explanation_prompt(verified_text)

    # Generate explanation
    return ask_ai(prompt)
