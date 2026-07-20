from pathlib import Path

from flask import Flask, render_template


BASE_DIR = Path(__file__).resolve().parent.parent
FRONTEND_DIR = BASE_DIR / "frontend"

app = Flask(
    __name__,
    template_folder=str(FRONTEND_DIR / "templates"),
    static_folder=str(FRONTEND_DIR / "static"),
)


def get_products():
    product_list = [
        {"id": "001", "name": "Fanta", "price": 100, "quantity": 10},
        {"id": "002", "name": "Coca", "price": 200, "quantity": 20},
        {"id": "003", "name": "Idol", "price": 300, "quantity": 30},
        {"id": "004", "name": "Sting", "price": 400, "quantity": 40},
        {"id": "005", "name": "Yoes", "price": 500, "quantity": 50},
        {"id": "006", "name": "Milk", "price": 600, "quantity": 60},
    ]

    for product in product_list:
        product["amount"] = product["price"] * product["quantity"]

    return product_list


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
    return render_template("products.html", products=get_products())
