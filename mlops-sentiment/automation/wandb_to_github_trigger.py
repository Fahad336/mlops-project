# automation/wandb_to_github_trigger.py
# Template script: after logging an artifact to W&B, promote it and trigger a GitHub Actions workflow to deploy.
# Requires: requests, PyGithub or direct REST calls.
import os
import requests

# User should fill these environment variables:
# GITHUB_REPO (owner/repo), GITHUB_TOKEN (PAT), WORKFLOW_FILENAME (e.g. deploy.yml), REF (branch)
GITHUB_REPO = os.environ.get("GITHUB_REPO")
GITHUB_TOKEN = os.environ.get("GITHUB_TOKEN")
WORKFLOW_FILENAME = os.environ.get("WORKFLOW_FILENAME", "deploy.yml")
REF = os.environ.get("REF", "main")

def trigger_workflow(inputs=None):
    url = f"https://api.github.com/repos/{GITHUB_REPO}/actions/workflows/{WORKFLOW_FILENAME}/dispatches"
    headers = {
        "Authorization": f"token {GITHUB_TOKEN}",
        "Accept": "application/vnd.github+json"
    }
    payload = {"ref": REF}
    if inputs:
        payload["inputs"] = inputs
    r = requests.post(url, json=payload, headers=headers)
    print("Trigger status:", r.status_code, r.text)
    return r

if __name__ == '__main__':
    # Example usage after obtaining artifact name from W&B
    artifact_name = os.environ.get("ARTIFACT_NAME")
    if artifact_name:
        trigger_workflow(inputs={"artifact": artifact_name})
    else:
        print("Set ARTIFACT_NAME environment variable to trigger deploy.")
