from flask import Flask, jsonify

app = Flask(__name__)

GH = "https://github.com/utsavshrestha101"

PROJECTS = [
    {
        "id": 1,
        "name": "CI/CD Pipeline with GitOps",
        "description": "Code push builds Docker images with GitHub Actions, updates a GitOps repo, and ArgoCD deploys to Kubernetes automatically.",
        "tags": ["GitHub Actions", "Docker", "Kubernetes", "ArgoCD"],
        "link": "https://github.com/Uts4v/portfolio-devops-practice",
        "link_text": "View on GitHub →",
    },
    {
        "id": 2,
        "name": "API Gateway and Autoscaling",
        "description": "APISIX gateway routing multiple frontends and backends with rate limiting, and KEDA scaling pods on demand.",
        "tags": ["APISIX", "KEDA", "Kubernetes", "Helm"],
        "link": "https://github.com/Uts4v/portfolio-gitops",
        "link_text": "View on GitHub →",
    },
    {
        "id": 3,
        "name": "Centralized Logging",
        "description": "Live Docker logs from every container, collected by Alloy, stored in Loki and shown in Grafana behind HTTPS.",
        "tags": ["Grafana", "Loki", "Alloy", "Nginx"],
    },
    {
        "id": 4,
        "name": "E-commerce Book Platform",
        "description": "Full-featured e-commerce website for books where users can purchase, rent, and download books in PDF format.",
        "tags": ["HTML", "CSS", "Django", "MySQL"],
        "link": GH,
        "link_text": "View on GitHub →",
    },
    {
        "id": 5,
        "name": "College Admission System",
        "description": "Java-based program for managing college admissions efficiently, with full CRUD functionality.",
        "tags": ["Java", "Database", "Management System"],
        "link": GH,
        "link_text": "View on GitHub →",
    },
    {
        "id": 6,
        "name": "Grocery Store Management",
        "description": "Java program for grocery store management with admin controls for inventory and customer purchases and ratings.",
        "tags": ["Java", "GUI", "Database"],
        "link": GH,
        "link_text": "View on GitHub →",
    },
    {
        "id": 7,
        "name": "Network Security Design",
        "description": "Network design with static IPs, firewall configuration, multi-layer switch setup, and VLAN implementation.",
        "tags": ["Network Design", "Security", "VLAN", "Firewall"],
        "link": GH,
        "link_text": "View on GitHub →",
    },
    {
        "id": 8,
        "name": "Sangraha Events Media",
        "description": "Professional poster and video editing work for Sangraha Events.",
        "tags": ["Design", "Video Editing", "Graphics"],
        "link": "https://www.utsavshrestha101.com.np",
        "link_text": "View Works →",
    },
]

@app.get("/health")
def health():
    return jsonify(status="ok", service="backend-projects")

@app.get("/api/projects")
def projects():
    return jsonify(PROJECTS)
