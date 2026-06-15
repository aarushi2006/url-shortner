# ⚡ PyShort — URL Shortener

A clean, full-stack URL shortener built with **Python + Flask + SQLite**.  
No external database needed — everything lives in a single `urls.db` file.

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python)
![Flask](https://img.shields.io/badge/Flask-3.0-lightgrey?logo=flask)
![SQLite](https://img.shields.io/badge/Database-SQLite-blue?logo=sqlite)
![License](https://img.shields.io/badge/License-MIT-green)

---

## ✨ Features

- 🔗 Shorten any URL to a 6-character code
- ✏️ Custom slugs (e.g. `/my-portfolio`)
- 📊 Click tracking for every short link
- 📋 History table showing all shortened URLs
- 🔁 REST API endpoints (JSON)
- 🌙 Dark mode UI

---

## 🚀 Quick Start

```bash
# 1. Clone the repo
git clone https://github.com/YOUR_USERNAME/url-shortener.git
cd url-shortener

# 2. Create a virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the app
python app.py

# 5. Open in browser
# http://127.0.0.1:5000
```

---

## 🗂️ Project Structure

```
url-shortener/
├── app.py              # Flask backend (all routes + DB logic)
├── requirements.txt    # Python dependencies
├── urls.db             # SQLite database (auto-created on first run)
└── templates/
    └── index.html      # Frontend (HTML + CSS + Vanilla JS)
```

---

## 📡 API Reference

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET`  | `/` | Homepage |
| `POST` | `/shorten` | Shorten a URL |
| `GET`  | `/<short_code>` | Redirect to original URL |
| `GET`  | `/stats/<short_code>` | Get click stats (JSON) |
| `GET`  | `/all` | List all shortened URLs (JSON) |

### POST `/shorten`
```
Form fields:
  url          (required)  Full URL to shorten
  custom_slug  (optional)  Custom short code
```

### Example Response
```json
{
  "short_url": "http://localhost:5000/aB3xKz",
  "short_code": "aB3xKz",
  "original_url": "https://example.com/very/long/url"
}
```

---

## 🌐 Deploy to Railway (Free)

```bash
# Install Railway CLI
npm install -g @railway/cli

# Login and deploy
railway login
railway init
railway up
```

Set environment variable:
```
SECRET_KEY=your-strong-random-key
```

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | Python 3.10+, Flask |
| Database | SQLite (built-in) |
| Frontend | HTML5, CSS3, Vanilla JS |
| Deployment | Railway / Render / Fly.io |

---

## 📄 License

MIT — free to use, modify, and distribute.