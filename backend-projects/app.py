from flask import Flask, jsonify

app = Flask(__name__)

PROJECTS = [
    {"id": 1, "name": "CI/CD Pipeline", "stack": ["GitHub Actions", "Docker", "GHCR"]},
    {"id": 2, "name": "Centralized Logging", "stack": ["Grafana", "Loki", "Alloy"]},
    {"id": 3, "name": "This Portfolio", "stack": ["Kubernetes", "APISIX", "ArgoCD", "KEDA"]},
]

@app.get("/health")
def health():
    return jsonify(status="ok", service="backend-projects")

@app.get("/api/projects")
def projects():
    return jsonify(PROJECTS)
