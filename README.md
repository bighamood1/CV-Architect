# CV Architect Web

CV Architect is a Flask foundation for a secure CV-building SaaS application. This delivery completes Phases 1 and 2 of the supplied specification: project architecture, configuration, extensions, a polished responsive base UI, the user model, database migration, registration, login, logout, CSRF protection, and a protected dashboard.

## Included in this phase

- Flask application factory and environment-based configuration
- Blueprints for public pages, authentication, and dashboard
- Flask-SQLAlchemy user model with Werkzeug password hashing
- Flask-Login session authentication and protected routes
- Flask-WTF validation and CSRF protection
- Safe post-login redirect handling
- Initial Flask-Migrate/Alembic migration for the users table
- Responsive landing, registration, login, dashboard, and error pages
- Automated tests for registration, password security, login, logout, validation, and route protection

CV creation, repeatable CV sections, the six templates, uploads, PDF generation, sharing, and optional AI are deliberately reserved for the later phases in the project specification.

## Technology stack

- Python 3.11+
- Flask 3
- SQLite
- Flask-SQLAlchemy
- Flask-Login
- Flask-WTF / WTForms
- Flask-Migrate / Alembic
- HTML, custom CSS, and vanilla JavaScript

## Local setup

```powershell
py -3.11 -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```

Replace `SECRET_KEY` in `.env` with a long random value before using the app outside local development.

## Initialize the database

```powershell
$env:FLASK_APP = "run.py"
flask db upgrade
```

The SQLite database is created under `instance/` by default.

## Run the application

```powershell
flask run --debug
```

Open `http://127.0.0.1:5000`.

## Run tests

```powershell
pytest -q
```

The test configuration uses an isolated in-memory SQLite database and disables CSRF only for test requests.

## Project structure

```text
cv_architect/
├── app/
│   ├── auth/                 # Registration, login, logout, forms
│   ├── dashboard/            # Protected dashboard
│   ├── main/                 # Public landing page
│   ├── static/               # Shared CSS and JavaScript
│   ├── templates/            # Base, auth, dashboard, error views
│   ├── __init__.py           # Application factory
│   ├── extensions.py         # Flask extensions
│   └── models.py             # SQLAlchemy models
├── migrations/               # Alembic migration repository
├── tests/                    # Authentication and security tests
├── config.py
├── requirements.txt
└── run.py
```

## Security notes

- Passwords are hashed with Werkzeug and are never stored as plain text.
- All forms are protected by Flask-WTF CSRF tokens in normal operation.
- Logout uses a POST request rather than a state-changing GET request.
- Protected routes require an authenticated session.
- Email addresses are normalized to lowercase and constrained as unique.
- The `next` redirect target is validated to prevent open redirects.
- Production configuration enables secure, HTTP-only, same-site cookies.

## Screenshots

Add screenshots here after launching the application locally or deploying it in a later phase.

## Next phase

Phase 3 should add the complete CV data model, its migration, ownership-aware dashboard CRUD, and authorization tests before the builder UI is introduced.
