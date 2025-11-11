📘 Address Book API (FastAPI + SQLite)

A minimal, production-ready FastAPI application for managing an address book with geolocation support.

Users can create, update, delete, and query addresses within a given distance from any latitude/longitude.

🚀 Features

✅ CRUD operations for addresses

✅ SQLite database using SQLModel

✅ Coordinate validation (latitude, longitude)

✅ Distance query using the Haversine formula

✅ Modular structure following FastAPI best practices

✅ Centralized logging

✅ Input validation and proper exception handling

✅ Ready for Docker & deployment (can be extended easily)

🗂️ Project Structure
addressbook/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI entry point
│   ├── config.py            # DB setup
│   ├── models.py            # SQLModel definitions
│   ├── schemas.py           # Pydantic models
│   ├── crud.py              # Database CRUD logic
│   ├── deps.py              # DB session dependency
│   ├── utils.py             # Helper functions (Haversine)
│   ├── logging_config.py    # Logging configuration
│   └── routers/
│       ├── __init__.py
│       └── addresses.py     # All /addresses endpoints
├── requirements.txt
├── run.sh/run.bat
└── venv/ or env/ (virtual environment)

⚙️ Setup & Installation
1️⃣ Clone or create the project
cd Downloads/fast_api_projects
mkdir addressbook
cd addressbook

2️⃣ Create and activate a virtual environment
🪟 Windows (Command Prompt)
python -m venv venv
env\Scripts\activate

🪟 Windows (PowerShell)
python -m venv venv
.\env\Scripts\Activate.ps1

🐧 Linux / macOS
python3 -m venv venv
source env/bin/activate

3️⃣ Install dependencies
pip install -r requirements.txt

4️⃣ Run the application

From your project root (don’t cd into app):

uvicorn app.main:app --reload --host 0.0.0.0 --port 8000


You should see:

INFO:     Started server process
INFO:     Application startup complete.


Then open:
👉 http://127.0.0.1:8000/docs

(Swagger UI is automatically available)

5️⃣ Database

SQLite file addresses.db will be automatically created on startup.

No manual migration is needed.

For production, you can easily replace SQLite with PostgreSQL in config.py.

🧪 Example API Usage
➕ Create a new address

POST /addresses/

Request body:

{
  "name": "My Office",
  "street": "MG Road",
  "city": "Bangalore",
  "latitude": 12.9716,
  "longitude": 77.5946
}


Response:

{
  "id": 1,
  "name": "My Office",
  "street": "MG Road",
  "city": "Bangalore",
  "latitude": 12.9716,
  "longitude": 77.5946,
  "created_at": "2025-11-10T14:15:00.123Z"
}

📋 Get all addresses

GET /addresses/

Response:

[
  {
    "id": 1,
    "name": "My Office",
    "street": "MG Road",
    "city": "Bangalore",
    "latitude": 12.9716,
    "longitude": 77.5946,
    "created_at": "2025-11-10T14:15:00.123Z"
  }
]

📍 Get addresses within distance

GET /addresses/within?latitude=12.9716&longitude=77.5946&distance_km=10

Response:

[
  {
    "id": 1,
    "name": "My Office",
    "street": "MG Road",
    "city": "Bangalore",
    "latitude": 12.9716,
    "longitude": 77.5946,
    "created_at": "2025-11-10T14:15:00.123Z"
  }
]

✏️ Update address

PATCH /addresses/{id}

Request:

{
  "city": "New Delhi"
}

❌ Delete address

DELETE /addresses/{id}

Returns 204 No Content on success.

🧰 Logging

Logs are written to:

address_book.log


and also printed in the console.
A rotating log handler keeps 3 backups of up to 5MB each.

💡 Notes for Production

Switch from SQLite → PostgreSQL in app/config.py for scalability.

Use gunicorn + uvicorn.workers.UvicornWorker behind a reverse proxy (like Nginx).

Add JWT authentication if needed.

Add unit tests with pytest.

Optionally add Docker & CI/CD for deployment.

