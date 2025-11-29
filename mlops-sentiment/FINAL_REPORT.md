# Final Report — MLOps Sentiment Project

## 1. Introduction
This project demonstrates a reproducible MLOps pipeline for binary sentiment classification (IMDB-style). The focus is on building the pipeline: versioning, experiment tracking, CI/CD, model registry, deployment, and serving.

## 2. Dataset
A small IMDB-style CSV sample is included at `data/imdb_sample.csv`. For full experiments, use the IMDB dataset or any larger text dataset. The included sample is for quick local testing.

## 3. Model and Training
Model: TF-IDF vectorizer + Logistic Regression (CPU-friendly).
Training script: `src/training/train.py` — logs metrics to W&B and registers a model artifact.

## 4. Experiment Tracking
Uses Weights & Biases (W&B) to log metrics, hyperparameters, and model artifacts. Configure `WANDB_API_KEY` in environment or GitHub secrets.

## 5. Version Control & CI/CD
- Code on GitHub.
- GitHub Actions workflows:
  - `train_and_register.yml` trains and logs artifacts to W&B.
  - `deploy.yml` builds container and deploys to Cloud Run.
The `automation/wandb_to_github_trigger.py` script can be used to trigger the deploy workflow after a new model is available.

## 6. Serving & Frontend
FastAPI backend in `api/app.py` loads the latest model (optionally from a W&B artifact) and exposes `/predict` and `/health`.
Streamlit frontend in `frontend/app.py` calls the backend `/predict` endpoint.

## 7. Deployment
Dockerfiles for backend and frontend are provided. Example GCP Cloud Run steps in `GCP/README_GCP_steps.txt`.

## 8. Reproducibility
- `requirements.txt` and Dockerfiles ensure reproducible environments.
- W&B artifacts provide model versioning.
- GitHub Actions automate training and deployment.

## 9. Trade-offs & Notes
- Using simple TF-IDF + LogisticRegression keeps compute low and reproducible.
- W&B model registry is convenient but may require manual promotion steps; automation scripts are provided as templates.
- Cloud Run is used for simplicity; scale and cost considerations apply.

## 10. Next Improvements
- Add unit tests and integration tests (pytest + requests).
- Add smoke tests in CI to verify deployed endpoints.
- Implement automatic model promotion to registry and full webhook-driven deployments.

## Project spec reference
Original project specification is included at: /mnt/data/MLOps Project.pdf
