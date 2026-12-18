from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
from core.settings import MODEL_NAME

print("Loading tokenizer...")

tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)

print("Loading model...")

model = AutoModelForSeq2SeqLM.from_pretrained(MODEL_NAME)

print("AI Model Loaded Successfully.")
