GCP Cloud Run deployment steps (example):

1. Authenticate locally (if using gcloud):
   gcloud auth activate-service-account --key-file=service-account.json
   gcloud config set project YOUR_GCP_PROJECT

2. Build & push container:
   gcloud builds submit --tag gcr.io/YOUR_GCP_PROJECT/mlops-sentiment-backend:latest .

3. Deploy to Cloud Run:
   gcloud run deploy mlops-sentiment-backend              --image gcr.io/YOUR_GCP_PROJECT/mlops-sentiment-backend:latest              --region YOUR_GCP_REGION              --platform managed              --allow-unauthenticated              --set-env-vars=WANDB_API_KEY=YOUR_WANDB_KEY,WANDB_ARTIFACT_NAME=YOUR_ARTIFACT:latest

4. (Optional) For frontend, deploy a second service or host Streamlit elsewhere.

Notes:
- Use GitHub Actions to automate builds; supply GCP service account JSON as GitHub secret (GCP_SA_KEY).
