from flask import Flask, jsonify, request

app = Flask(__name__)
users = {}  # in-memory for now; we add a database in a later stage

@app.get("/health")
def health():
    return jsonify(status="ok", service="backend-auth")

@app.post("/api/auth/register")
def register():
    data = request.get_json(silent=True) or {}
    name, password = data.get("username"), data.get("password")
    if not name or not password:
        return jsonify(error="username and password required"), 400
    if name in users:
        return jsonify(error="user already exists"), 409
    users[name] = password
    return jsonify(message="registered", username=name), 201

@app.post("/api/auth/login")
def login():
    data = request.get_json(silent=True) or {}
    if users.get(data.get("username")) == data.get("password"):
        return jsonify(message="login ok")
    return jsonify(error="invalid credentials"), 401
