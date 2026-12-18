def is_drug_question(question):

    keywords = [
        "drug",
        "medicine",
        "tablet",
        "capsule",
        "paracetamol",
        "ibuprofen",
        "crocin",
        "dosage",
        "side effect",
        "uses"
    ]

    question = question.lower()

    return any(keyword in question for keyword in keywords)


def is_interaction_question(question):

    keywords = [
        "interaction",
        "combine",
        "take together",
        "safe",
        "with",
        "mix"
    ]

    question = question.lower()

    return any(keyword in question for keyword in keywords)
