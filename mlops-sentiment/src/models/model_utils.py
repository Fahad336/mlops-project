# src/models/model_utils.py
import joblib
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

def build_pipeline():
    pipeline = Pipeline([
        ("tfidf", TfidfVectorizer(max_features=10000, ngram_range=(1,2))),
        ("clf", LogisticRegression(max_iter=1000))
    ])
    return pipeline

def save_model(pipeline, path="models/sentiment_pipeline.joblib"):
    joblib.dump(pipeline, path)

def load_model(path="models/sentiment_pipeline.joblib"):
    return joblib.load(path)
