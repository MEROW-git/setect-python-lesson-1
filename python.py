from backend.app import app
from backend.database import initialize_database, test_connection


if __name__ == "__main__":
    try:
        database_name = test_connection()
        initialize_database()
    except Exception as error:
        print(f"MySQL connection failed: {error}")
        raise SystemExit(1)

    print(f"MySQL connected successfully! Database: {database_name}")
    print("Test it here: http://127.0.0.1:5000")
    app.run(debug=True, use_reloader=False)
