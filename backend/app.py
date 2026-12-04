import os
from flask import Flask, jsonify, request
from flask_cors import CORS
import pymysql

app = Flask(__name__)
CORS(app)

APP_ENV = os.getenv("APP_ENV", "dev")
DB_HOST = os.getenv("DB_HOST", "")
DB_USER = os.getenv("DB_USER", "")
DB_PASSWORD = os.getenv("DB_PASSWORD", "")
DB_NAME = os.getenv("DB_NAME", "appdb")


def get_db_connection():
    if not DB_HOST:
        return None
    return pymysql.connect(
        host=DB_HOST,
        user=DB_USER,
        password=DB_PASSWORD,
        database=DB_NAME,
        cursorclass=pymysql.cursors.DictCursor,
        connect_timeout=3,
    )


@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "healthy",
        "environment": APP_ENV,
        "service": "backend-api"
    }), 200


@app.route("/api/info", methods=["GET"])
def info():
    db_status = "not_configured"
    if DB_HOST:
        try:
            conn = get_db_connection()
            conn.close()
            db_status = "connected"
        except Exception as e:
            db_status = f"error: {str(e)}"

    return jsonify({
        "application": "Three-Tier Multi-Env Portfolio App",
        "environment": APP_ENV,
        "database_status": db_status
    }), 200


@app.route("/api/tasks", methods=["GET", "POST"])
def tasks():
    if not DB_HOST:
        if request.method == "POST":
            data = request.get_json(silent=True) or {}
            return jsonify({"message": "Simulated create (no DB attached)", "task": data.get("title", "")}), 201
        return jsonify({
            "environment": APP_ENV,
            "tasks": [
                {"id": 1, "title": "Configure GitHub Actions CI"},
                {"id": 2, "title": "Deploy ECS Fargate via Terraform"}
            ]
        }), 200

    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute(
                "CREATE TABLE IF NOT EXISTS tasks (id INT AUTO_INCREMENT PRIMARY KEY, title VARCHAR(255) NOT NULL)"
            )
            if request.method == "POST":
                data = request.get_json(silent=True) or {}
                title = data.get("title", "").strip()
                if not title:
                    return jsonify({"error": "Title is required"}), 400
                cursor.execute("INSERT INTO tasks (title) VALUES (%s)", (title,))
                conn.commit()
                return jsonify({"message": "Task created", "title": title}), 201

            cursor.execute("SELECT id, title FROM tasks ORDER BY id DESC")
            rows = cursor.fetchall()
            return jsonify({"environment": APP_ENV, "tasks": rows}), 200
    finally:
        conn.close()


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

# trigger ci
