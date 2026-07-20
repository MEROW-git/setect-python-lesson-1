from pathlib import Path

import os
import sqlite3

from flask import Flask, abort, flash, redirect, render_template, request, url_for

from backend.database import (
    create_product,
    delete_product,
    fetch_dashboard_summary,
    fetch_product,
    fetch_products,
    initialize_database,
    update_product,
)


BASE_DIR = Path(__file__).resolve().parent.parent
FRONTEND_DIR = BASE_DIR / "frontend"

app = Flask(
    __name__,
    template_folder=str(FRONTEND_DIR / "templates"),
    static_folder=str(FRONTEND_DIR / "static"),
)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "flask-crud-lab-dev-key")

initialize_database()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/dashboard")
def dashboard():
    summary = fetch_dashboard_summary()
    inventory = [dict(product) for product in fetch_products()]
    max_quantity = max((product["quantity"] for product in inventory), default=1) or 1
    for product in inventory:
        product["stock_percent"] = round(product["quantity"] / max_quantity * 100)
    stats = [
        {"title": "Inventory Value", "value": f"${summary['inventory_value']:,.2f}", "note": "Calculated from price x quantity", "style": "sales"},
        {"title": "Products", "value": f"{summary['product_count']:,}", "note": "Products stored in SQLite", "style": "orders"},
        {"title": "Units In Stock", "value": f"{summary['total_quantity']:,}", "note": "Total available quantity", "style": "visitors"},
    ]
    return render_template("dashboard.html", stats=stats, products=inventory)


@app.route("/products")
def products():
    return render_template("products.html", products=fetch_products())


def validate_product_form(form, product_id=None):
    values = {
        "id": product_id or form.get("id", "").strip(),
        "name": form.get("name", "").strip(),
        "price": form.get("price", "").strip(),
        "quantity": form.get("quantity", "").strip(),
    }
    errors = []

    if not values["id"]:
        errors.append("Product ID is required.")
    if not values["name"]:
        errors.append("Product name is required.")

    try:
        price = float(values["price"])
        if price < 0:
            raise ValueError
    except ValueError:
        errors.append("Price must be zero or greater.")
        price = None

    try:
        quantity = int(values["quantity"])
        if quantity < 0:
            raise ValueError
    except ValueError:
        errors.append("Quantity must be a whole number of zero or greater.")
        quantity = None

    return values, errors, price, quantity


@app.route("/products/add", methods=["GET", "POST"])
def add_product():
    values = {"id": "", "name": "", "price": "", "quantity": ""}
    errors = []
    if request.method == "POST":
        values, errors, price, quantity = validate_product_form(request.form)
        if not errors:
            try:
                create_product(values["id"], values["name"], price, quantity)
            except sqlite3.IntegrityError:
                errors.append("That product ID already exists.")
            else:
                flash("Product added successfully.", "success")
                return redirect(url_for("products"))

    return render_template("product_form.html", page_title="Add Product", submit_label="Add Product", product=values, errors=errors, is_edit=False)


@app.route("/products/<product_id>/edit", methods=["GET", "POST"])
def edit_product(product_id):
    existing_product = fetch_product(product_id)
    if existing_product is None:
        abort(404)

    values = dict(existing_product)
    errors = []
    if request.method == "POST":
        values, errors, price, quantity = validate_product_form(request.form, product_id)
        if not errors:
            update_product(product_id, values["name"], price, quantity)
            flash("Product updated successfully.", "success")
            return redirect(url_for("products"))

    return render_template("product_form.html", page_title="Edit Product", submit_label="Update Product", product=values, errors=errors, is_edit=True)


@app.post("/products/<product_id>/delete")
def remove_product(product_id):
    if fetch_product(product_id) is None:
        abort(404)
    delete_product(product_id)
    flash("Product deleted successfully.", "success")
    return redirect(url_for("products"))
