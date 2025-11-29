# src/training/train.py
import os
import argparse
from sklearn.metrics import accuracy_score, f1_score
from src.preprocessing.preprocess import load_dataset, prepare_data
from src.models.model_utils import build_pipeline, save_model
from src.wandb_utils import wandb_init, log_artifact

def train(args):
    df = load_dataset(args.data_path)
    X_train, X_test, y_train, y_test = prepare_data(df)

    pipeline = build_pipeline()
    pipeline.fit(X_train, y_train)

    preds = pipeline.predict(X_test)
    acc = accuracy_score(y_test, preds)
    f1 = f1_score(y_test, preds)

    # Save model locally
    os.makedirs(args.output_dir, exist_ok=True)
    model_path = os.path.join(args.output_dir, "sentiment_pipeline.joblib")
    save_model(pipeline, model_path)

    # Log to W&B
    run = wandb_init(project=args.wandb_project, run_name=args.run_name)
    run.config.update(vars(args))
    run.log({"accuracy": acc, "f1": f1})
    artifact = log_artifact(model_path, artifact_name=f"{args.wandb_project}_sentiment")
    run.finish()

    print(f"Accuracy: {acc:.4f} F1: {f1:.4f}")
    print("Model saved to:", model_path)
    return model_path

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--data_path", default="data/imdb_sample.csv")
    parser.add_argument("--output_dir", default="models")
    parser.add_argument("--wandb_project", default="mlops-sentiment")
    parser.add_argument("--run_name", default="run_local")
    args = parser.parse_args()
    train(args)
