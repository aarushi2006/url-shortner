from flask import Flask, render_template, request, redirect, jsonify, abort
import sqlite3, string, random, os
from datetime import datetime

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "dev-secret-key")

DB_PATH = "urls.db"
BASE_CHARS = string.ascii_letters + string.digits

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with get_db() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS urls (
                id         INTEGER PRIMARY KEY AUTOINCREMENT,
                original   TEXT    NOT NULL,
                short_code TEXT    NOT NULL UNIQUE,
                clicks     INTEGER DEFAULT 0,
                created_at TEXT    NOT NULL
            )
        """)

def generate_short_code():
    with get_db() as conn:
        while True:
            code = ''.join(random.choices(BASE_CHARS, k=6))
            exists = conn.execute("SELECT id FROM urls WHERE short_code = ?", (code,)).fetchone()
            if not exists:
                return code

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/shorten", methods=["POST"])
def shorten():
    url = request.form.get("url", "").strip()
    if not url:
        return jsonify({"error": "URL is required"}), 400

    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    slug = request.form.get("custom_slug", "").strip()
    short_code = slug if slug else generate_short_code()
    created_at = datetime.now().isoformat(timespec="seconds")

    try:
        with get_db() as conn:
            conn.execute(
                "INSERT INTO urls (original, short_code, clicks, created_at) VALUES (?, ?, 0, ?)",
                (url, short_code, created_at)
            )
    except sqlite3.IntegrityError:
        return jsonify({"error": f"Slug '{short_code}' is already taken."}), 409

    return jsonify({
        "short_url":    f"{request.host_url}{short_code}",
        "short_code":   short_code,
        "original_url": url
    })

@app.route("/<short_code>")
def redirect_url(short_code):
    with get_db() as conn:
        row = conn.execute("SELECT original FROM urls WHERE short_code = ?", (short_code,)).fetchone()
        if not row:
            abort(404)
        conn.execute("UPDATE urls SET clicks = clicks + 1 WHERE short_code = ?", (short_code,))
    return redirect(row["original"], code=301)

@app.route("/stats/<short_code>")
def stats(short_code):
    with get_db() as conn:
        row = conn.execute("SELECT * FROM urls WHERE short_code = ?", (short_code,)).fetchone()
    if not row:
        return jsonify({"error": "Not found"}), 404
    return jsonify({
        "short_code":   row["short_code"],
        "original_url": row["original"],
        "clicks":       row["clicks"],
        "created_at":   row["created_at"],
        "short_url":    f"{request.host_url}{short_code}"
    })

@app.route("/all")
def all_urls():
    with get_db() as conn:
        rows = conn.execute("SELECT * FROM urls ORDER BY id DESC").fetchall()
    return jsonify([{
        "short_code":   r["short_code"],
        "original_url": r["original"],
        "clicks":       r["clicks"],
        "created_at":   r["created_at"],
        "short_url":    f"{request.host_url}{r['short_code']}"
    } for r in rows])

if __name__ == "__main__":
    init_db()
    app.run(debug=True)