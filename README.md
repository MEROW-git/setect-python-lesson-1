# Flask Bootstrap Labs

A Flask and Bootstrap project with backend code in the backend folder and frontend files in the frontend folder. Product data is managed with full MySQL CRUD operations.

## Project Structure

~~~text
SU15/
+-- backend/
|   +-- __init__.py
|   +-- app.py
|   +-- database.py
|   +-- schema.sql
+-- frontend/
|   +-- static/
|   |   +-- css/style.css
|   |   +-- img/flask-logo.svg
|   +-- templates/
|       +-- base.html
|       +-- dashboard.html
|       +-- index.html
|       +-- product_form.html
|       +-- products.html
|       +-- sidebar.html
+-- python.py
+-- requirements.txt
+-- .gitignore
+-- README.md
~~~

## Setup

Install the project dependency:

~~~powershell
python -m pip install -r requirements.txt
~~~

## Run

Start the Flask app:

~~~powershell
python python.py
~~~

Then open http://127.0.0.1:5000.

## Pages

~~~text
/           Home page with Flask logo
/dashboard  Live MySQL inventory dashboard
/products   View and delete products
/products/add               Add a product
/products/PRODUCT_ID/edit   Edit and update a product
~~~

All pages use the shared Bootstrap layout in frontend/templates/base.html.
Copy `.env.example` to `.env` and add the MySQL connection values. The app automatically creates and seeds the `products` table in the configured database when it starts.
