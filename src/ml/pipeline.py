from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from src.nlp.preprocess import clean_text


class CleanTextTransformer:
    """scikit-learn compatible transformer to clean text inside a Pipeline."""

    def fit(self, X, y=None):
        return self

    def transform(self, X):
        return [clean_text(t) for t in X]

def build_pipeline() -> Pipeline:
    return Pipeline([
        ("cleaner", CleanTextTransformer()),
        ("tfidf", TfidfVectorizer(
            ngram_range=(1, 2),
            max_features=5000
        )),
        ("clf", LogisticRegression(max_iter=200))
    ])
