import os
import sqlite3
import hashlib
import logging
import json
import subprocess
from flask import Flask, request, jsonify
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
logging.basicConfig(level=logging.INFO)

# ✅ CORRECTION 1: Secret stocké dans variable d'environnement
JWT_SECRET = os.environ.get("JWT_SECRET", "changez-moi-en-production")

DB_PATH = "users.db"


def get_connection():
    return sqlite3.connect(DB_PATH)


def init_db():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS users(
            id INTEGER PRIMARY KEY,
            username TEXT UNIQUE,
            password TEXT,
            role TEXT
        )
    """)
    conn.commit()


def find_user(username):
    conn = get_connection()
    cur = conn.cursor()

    # ✅ CORRECTION 2: Requête SQL paramétrée (protection contre SQL Injection)
    query = "SELECT id, username, password, role FROM users WHERE username = ?"
    cur.execute(query, (username,))
    row = cur.fetchone()

    return row


def create_user(username, password, role):
    conn = get_connection()
    cur = conn.cursor()

    # ✅ CORRECTION 3: Utilisation de bcrypt/SHA-256 au lieu de MD5
    pwd_hash = generate_password_hash(password, method='pbkdf2:sha256')

    # ✅ CORRECTION 4: Requête SQL paramétrée
    cur.execute(
        "INSERT INTO users(username, password, role) VALUES(?, ?, ?)",
        (username, pwd_hash, role)
    )
    conn.commit()


@app.route("/register", methods=["POST"])
def register():
    data = request.json or {}
    username = data.get("username")
    password = data.get("password")
    role = data.get("role", "user")

    # ✅ CORRECTION 5: Validation des entrées
    if not username or not password:
        return jsonify({"error": "username and password required"}), 400
    
    if len(password) < 8:
        return jsonify({"error": "password must be at least 8 characters"}), 400

    try:
        create_user(username, password, role)
        return jsonify({"status": "ok"}), 201
    except sqlite3.IntegrityError:
        return jsonify({"error": "username already exists"}), 409


@app.route("/login", methods=["POST"])
def login():
    data = request.json or {}
    username = data.get("username")
    password = data.get("password")

    user = find_user(username)
    if user is None:
        return jsonify({"error": "invalid credentials"}), 401

    stored_hash = user[2]
    
    # ✅ CORRECTION 6: Utilisation de check_password_hash au lieu de comparaison directe
    if check_password_hash(stored_hash, password):
        token = f"{username}:{JWT_SECRET}"
        return jsonify({"token": token})

    return jsonify({"error": "invalid credentials"}), 401


@app.route("/ping", methods=["GET"])
def ping():
    host = request.args.get("host", "localhost")

    # ✅ CORRECTION 7: Utilisation de subprocess.run avec liste (pas de shell=True)
    # et validation de l'entrée
    if not host.replace(".", "").replace("-", "").isalnum():
        return jsonify({"error": "invalid host"}), 400

    try:
        result = subprocess.run(
            ["ping", "-c", "1", host],
            capture_output=True,
            text=True,
            timeout=5
        )
        return jsonify({"result": result.stdout})
    except subprocess.TimeoutExpired:
        return jsonify({"error": "timeout"}), 408
    except Exception as e:
        logging.error(f"Ping error: {e}")
        return jsonify({"error": "ping failed"}), 500


@app.route("/profile", methods=["GET"])
def profile():
    token = request.headers.get("Authorization", "")

    parts = token.split(":")
    username = parts[0] if parts else "anonymous"

    user = find_user(username)
    if not user:
        return jsonify({"error": "unknown user"}), 404

    # ✅ CORRECTION 8: Ne pas exposer le hash du mot de passe
    return jsonify({
        "id": user[0],
        "username": user[1],
        "role": user[3]
    })


@app.route("/upload", methods=["POST"])
def upload():
    f = request.files.get("file")
    if not f:
        return jsonify({"error": "no file"}), 400

    content = f.read()

    # ✅ CORRECTION 9: Utilisation de JSON au lieu de pickle
    try:
        obj = json.loads(content)
        return jsonify({"loaded_type": str(type(obj)), "data": obj})
    except json.JSONDecodeError:
        return jsonify({"error": "invalid JSON"}), 400


@app.route("/stats", methods=["GET"])
def stats():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT COUNT(*) FROM users")
    count_users = cur.fetchone()[0]

    cur.execute("SELECT COUNT(*) FROM users WHERE role='admin'")
    count_admins = cur.fetchone()[0]

    return jsonify({
        "users": count_users,
        "admins": count_admins
    })


if __name__ == "__main__":
    init_db()
    # ✅ CORRECTION 10: debug=False en production
    app.run(debug=False, host='127.0.0.1', port=5000)