import joblib
from functools import lru_cache

from src.core.config import settings
from src.core.exceptions import ModelNotLoadedError

@lru_cache(maxsize=1)
def load_model():
    if not settings.model_path.exists():
        raise ModelNotLoadedError(
            f"Model file not found at {settings.model_path}. Train the model first."
        )
    return joblib.load(settings.model_path)

def predict_disease(text: str) -> str:
    model = load_model()
    return model.predict([text])[0]
