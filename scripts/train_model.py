"""Entry point script to train the Symptom -> Disease model."""
import sys
from pathlib import Path

# Allow importing the diagnostic_ai package when running this script directly.
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.append(str(ROOT))

from src.ml.training import train_and_save_model  # noqa: E402

if __name__ == "__main__":
    train_and_save_model()
