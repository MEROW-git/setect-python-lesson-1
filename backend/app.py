from pathlib import Path

from flask import Flask, render_template

from backend.database import fetch_products, initialize_database


BASE_DIR = Path(__file__).resolve().parent.parent
FRONTEND_DIR = BASE_DIR / "frontend"

app = Flask(
    __name__,
    template_folder=str(FRONTEND_DIR / "templates"),
    static_folder=str(FRONTEND_DIR / "static"),
)

initialize_database()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/dashboard")
def dashboard():
    stats = [
        {"title": "Weekly Sales", "value": "$ 15,0000", "note": "Increased by 60%", "style": "sales"},
        {"title": "Weekly Orders", "value": "45,6334", "note": "Decreased by 10%", "style": "orders"},
        {"title": "Visitors Online", "value": "95,5741", "note": "Increased by 5%", "style": "visitors"},
    ]
    return render_template("dashboard.html", stats=stats)


@app.route("/products")
def products():
    return render_template("products.html", products=fetch_products())
