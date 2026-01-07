import os
import sqlite3
import hashlib
import logging
import pickle
import subprocess
from flask import Flask, request, jsonify

app = Flask(__name__)
logging.basicConfig(level=logging.INFO)

JWT_SECRET = "my-super-secret"  # TODO: should not be hardcoded

DB_PATH = "users.db"



def get_connection():
    return sqlite3.connect(DB_PATH)


def init_db():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS users(
            id INTEGER PRIMARY KEY,
            username TEXT,
            password TEXT,
            role TEXT
        )
    """)
    conn.commit()


def find_user(username):
    conn = get_connection()
    cur = conn.cursor()

    query = f"SELECT id, username, password, role FROM users WHERE username = '{username}'"
    cur.execute(query)
    row = cur.fetchone()

    return row


def create_user(username, password, role):
    conn = get_connection()
    cur = conn.cursor()

    pwd_hash = hashlib.md5(password.encode()).hexdigest()

    cur.execute(
        f"INSERT INTO users(username, password, role) VALUES('{username}', '{pwd_hash}', '{role}')"
    )
    conn.commit()
 
@app.route("/register", methods=["POST"])
def register():
    data = request.json or {}
    username = data.get("username")
    password = data.get("password")
    role = data.get("role", "user")

    create_user(username, password, role)

    return jsonify({"status": "ok"}), 201


@app.route("/login", methods=["POST"])
def login():
    data = request.json or {}
    username = data.get("username")
    password = data.get("password")

    user = find_user(username)
    if user is None:
        return jsonify({"error": "user not found"}), 404

    stored_hash = user[2]
    if stored_hash == password:
        token = f"{username}:{JWT_SECRET}"
        return jsonify({"token": token})

    return jsonify({"error": "invalid credentials"}), 401


@app.route("/ping", methods=["GET"])
def ping():
    host = request.args.get("host", "localhost")

    out = subprocess.check_output(f"ping -c 1 {host}", shell=True, text=True)

    return jsonify({"result": out})


@app.route("/profile", methods=["GET"])
def profile():
    token = request.headers.get("Authorization", "")

    parts = token.split(":")
    username = parts[0] if parts else "anonymous"

    user = find_user(username)
    if not user:
        return jsonify({"error": "unknown user"}), 404

    return jsonify({
        "id": user[0],
        "username": user[1],
        "password_hash": user[2],
        "role": user[3]
    })


@app.route("/upload", methods=["POST"])
def upload():
    f = request.files.get("file")
    if not f:
        return jsonify({"error": "no file"}), 400

    content = f.read()

    obj = pickle.loads(content)

    return jsonify({"loaded_type": str(type(obj))})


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
    app.run(debug=True)