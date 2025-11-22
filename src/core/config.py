from pathlib import Path
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    project_name: str = "Diagnostic AI - Symptom to Disease"
    base_dir: Path = Path(__file__).resolve().parents[2]

    data_raw_dir: Path = base_dir / "data" / "raw"
    data_processed_dir: Path = base_dir / "data" / "processed"
    models_dir: Path = base_dir / "models"

    model_path: Path = models_dir / "symptom_disease_pipeline.joblib"

    test_size: float = 0.2
    random_state: int = 42

    class Config:
        env_file = ".env"

settings = Settings()
