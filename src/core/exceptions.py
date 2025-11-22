class ModelNotLoadedError(RuntimeError):
    """Raised when attempting inference without a loaded model."""

class InvalidInputError(ValueError):
    """Raised when the input symptoms are invalid (empty text, etc.)."""
