# Flask Bootstrap Labs

A small Flask project with backend code in `backend` and frontend files in `frontend`. The app now includes Bootstrap on every page.

## Project Structure

```text
SU15/
|-- backend/
|   |-- __init__.py
|   `-- app.py
|-- frontend/
|   |-- static/
|   |   |-- css/
|   |   |   `-- style.css
|   |   `-- img/
|   |       `-- flask-logo.svg
|   `-- templates/
|       |-- base.html
|       |-- dashboard.html
|       |-- index.html
|       `-- products.html
|-- python.py
|-- requirements.txt
|-- .gitignore
`-- README.md
```

## Setup

Install the project dependency:

```powershell
python -m pip install -r requirements.txt
```

## Run

Start the Flask app:

```powershell
python python.py
```

Then open this link in your browser:

```text
http://127.0.0.1:5000
```

## Pages

```text
/           Home page with Flask logo
/dashboard  Bootstrap dashboard page
/products   Bootstrap product list table
```

All pages use the shared Bootstrap layout in `frontend/templates/base.html`.
