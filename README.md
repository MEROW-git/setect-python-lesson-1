# Flask Bootstrap Labs

A Flask and Bootstrap project with backend code in the backend folder and frontend files in the frontend folder. Product data is fetched from a SQLite database.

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
/dashboard  Bootstrap dashboard page
/products   Product list fetched from SQLite
~~~

All pages use the shared Bootstrap layout in frontend/templates/base.html.
The app automatically creates and seeds backend/products.db the first time it runs.
