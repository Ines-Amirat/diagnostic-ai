import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
import joblib

from src.core.config import settings
from src.ml.pipeline import build_pipeline


def load_training_data() -> pd.DataFrame:
    path = settings.data_raw_dir / "symptoms_dataset.csv"
    df = pd.read_csv(path)
    df = df.dropna(subset=["text", "label"])
    return df


def train_and_save_model():
    df = load_training_data()
    X = df["text"]
    y = df["label"]

    # IMPORTANT: stratify removed because dataset is small
    X_train, X_test, y_train, y_test = train_test_split(
        X, y,
        test_size=settings.test_size,
        random_state=settings.random_state,
        stratify=None
    )

    pipeline = build_pipeline()
    pipeline.fit(X_train, y_train)

    y_pred = pipeline.predict(X_test)
    print("=== Classification report ===")
    print(classification_report(y_test, y_pred))

    settings.models_dir.mkdir(parents=True, exist_ok=True)
    joblib.dump(pipeline, settings.model_path)
    print(f"Model saved to {settings.model_path}")
