# First Flask Lab

A small starter project using the Flask framework. When you run `python.py`, Flask starts a local web server and shows a page with the message `Hello Flask Framework` and a Flask logo.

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
|       `-- index.html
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

## Expected Result

The web page should display:

```text
Hello Flask Framework
```

It should also show the Flask logo above the text.
