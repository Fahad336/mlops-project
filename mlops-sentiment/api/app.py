# api/app.py
import os
from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import wandb
from typing import List

class PredictRequest(BaseModel):
    texts: List[str]

app = FastAPI(title="Sentiment API")

MODEL_PATH = os.environ.get("MODEL_PATH", "/app/models/sentiment_pipeline.joblib")
WANDB_PROJECT = os.environ.get("WANDB_PROJECT", "mlops-sentiment")
WANDB_ARTIFACT_NAME = os.environ.get("WANDB_ARTIFACT_NAME", None)

model = None

def download_latest_artifact(artifact_name=None, local_path=MODEL_PATH):
    if artifact_name:
        api = wandb.Api()
        art = api.artifact(artifact_name)
        art_dir = art.download()
        import glob, os, shutil
        files = glob.glob(os.path.join(art_dir, "**/*.joblib"), recursive=True)
        if files:
            src = files[0]
            os.makedirs(os.path.dirname(local_path), exist_ok=True)
            shutil.copy(src, local_path)
            return local_path
    return None

@app.on_event("startup")
def load_model():
    global model
    if WANDB_ARTIFACT_NAME:
        try:
            download_latest_artifact(WANDB_ARTIFACT_NAME)
        except Exception as e:
            print("Artifact download failed:", e)
    try:
        model = joblib.load(MODEL_PATH)
        print("Model loaded from", MODEL_PATH)
    except Exception as e:
        print("Could not load model at startup:", e)
        model = None

@app.get("/health")
def health():
    return {"status": "ok", "model_loaded": model is not None}

@app.post("/predict")
def predict(req: PredictRequest):
    if model is None:
        return {"error": "model not loaded"}
    preds = model.predict(req.texts)
    proba = None
    try:
        proba = model.predict_proba(req.texts).tolist()
    except Exception:
        proba = None
    return {"predictions": preds.tolist() if hasattr(preds, "tolist") else preds, "proba": proba}
