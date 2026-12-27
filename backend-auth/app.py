from flask import Flask, jsonify, request
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
users = {}  # in-memory for now; Postgres comes later

@app.get("/health")
def health():
    return jsonify(status="ok", service="backend-auth")

@app.post("/api/auth/register")
def register():
    data = request.get_json(silent=True) or {}
    name = (data.get("username") or "").strip()
    password = data.get("password") or ""
    if not name or len(password) < 8:
        return jsonify(error="username required and password must be at least 8 characters"), 400
    if name in users:
        return jsonify(error="user already exists"), 409
    users[name] = generate_password_hash(password)
    return jsonify(message="registered", username=name), 201

@app.post("/api/auth/login")
def login():
    data = request.get_json(silent=True) or {}
    stored = users.get((data.get("username") or "").strip())
    if stored and check_password_hash(stored, data.get("password") or ""):
        return jsonify(message="login ok", username=data["username"].strip())
    return jsonify(error="invalid credentials"), 401
