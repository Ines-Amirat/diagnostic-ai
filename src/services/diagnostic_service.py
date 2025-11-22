from src.core.entities import SymptomsInput
from src.core.exceptions import InvalidInputError
from src.ml.inference import predict_disease

def diagnose(symptoms: SymptomsInput) -> str:
    text = (symptoms.text or "").strip()
    if not text:
        raise InvalidInputError("Symptoms text cannot be empty.")
    return predict_disease(text)
