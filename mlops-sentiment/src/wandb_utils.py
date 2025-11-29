# src/wandb_utils.py
import wandb

def wandb_init(project="mlops-sentiment", run_name=None):
    return wandb.init(project=project, name=run_name, reinit=True)

def log_artifact(model_path, artifact_name="sentiment_model", artifact_type="model", description=None):
    artifact = wandb.Artifact(artifact_name, type=artifact_type, description=description)
    artifact.add_file(model_path)
    wandb.log_artifact(artifact)
    return artifact
