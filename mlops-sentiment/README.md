# MLOps Sentiment — End-to-End

## Overview
Binary sentiment classification (IMDB sample). CPU-friendly pipeline with reproducible training, W&B tracking and artifact registry, FastAPI serving and Streamlit frontend.

## Project spec (uploaded)
The original project specification is included at: /mnt/data/MLOps Project.pdf

## Quickstart (local)
1. Create a virtualenv:
   ```bash
   python -m venv .venv && source .venv/bin/activate
   pip install -r requirements.txt
   ```
2. Train locally:
   ```bash
   python src/training/train.py --data_path data/imdb_sample.csv --output_dir models --wandb_project mlops-sentiment --run_name local
   ```
   Make sure `WANDB_API_KEY` is set in environment for W&B logging.
3. Run backend:
   ```bash
   cd api
   uvicorn app:app --reload --host 0.0.0.0 --port 8000
   ```
4. Run frontend:
   ```bash
   cd frontend
   streamlit run app.py
   ```
## CI/CD
- See `.github/workflows` for train & deploy actions.

## Deployment (GCP Cloud Run)
- Provide `GCP_PROJECT`, `GCP_SA_KEY`, `GCP_REGION`, and `WANDB_API_KEY` as GitHub Secrets.
