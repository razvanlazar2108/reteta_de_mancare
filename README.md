# Recipe Manager — Full-Stack Web Application

A decoupled full-stack web application for creating, viewing, updating, and deleting cooking recipes. Built with a **Python (Flask)** REST API backend, **SQLite** persistence via SQLAlchemy, and a **Vanilla JavaScript** frontend.

## Tech Stack
* **Backend:** Python 3, Flask, Flask-SQLAlchemy, Flask-CORS
* **Database:** SQLite (`app.db`)
* **Frontend:** HTML5, CSS3, JavaScript (Fetch API)

## Project Structure
```text
recipe_app/
├── backend/
│   ├── app.py              # Flask application factory & RESTful API endpoints
│   ├── models.py           # SQLAlchemy database models
│   ├── config.py           # Application & database configuration
│   └── requirements.txt    # Python dependencies
└── frontend/
    ├── index.html          # Main UI
    ├── css/                # Stylesheets
    └── js/                 # API integration & DOM manipulation
```

## REST API Endpoints

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/api/recipes` | Retrieve all recipes (`200 OK`) |
| `POST` | `/api/recipes` | Add a new recipe (`201 Created`) |
| `PUT` | `/api/recipes/<id>` | Update an existing recipe (`200 OK`) |
| `DELETE` | `/api/recipes/<id>` | Delete a recipe (`204 No Content`) |

## Setup & Running Locally

### 1. Start the Backend API
```bash
cd recipe_app/backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python app.py
```
The API server runs at `http://127.0.0.1:5000`.

### 2. Open the Frontend
Open `recipe_app/frontend/index.html` in your browser (or serve it via VS Code Live Server).
