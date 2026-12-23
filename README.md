# Task Management Backend

A REST API for user registration, authentication, and per-user task management built with FastAPI and SQLAlchemy.

## Features

- User registration and login
- JWT authentication
- Registration confirmation email
- Create, read, update, and delete tasks
- Task ownership and authorization
- PostgreSQL database support
- Alembic schema migrations
- Interactive Swagger and ReDoc API documentation

## Tech Stack

- Python
- FastAPI
- SQLAlchemy
- Pydantic
- PostgreSQL
- Alembic
- PyJWT
- pwdlib
- FastAPI-Mail

## Project Structure

```text
main.py                 # FastAPI application entry point
src/task/               # Task routes, DTOs, controller, and model
src/user/               # User routes, DTOs, controller, authentication, and model
src/utils/db.py         # SQLAlchemy engine, session factory, and database dependency
src/utils/helpers.py    # JWT authentication dependency
src/utils/mail.py       # Registration email configuration
migrations/             # Alembic migration environment and revisions
```

## Prerequisites

- Python 3.10 or newer
- PostgreSQL
- A virtual environment tool

## Installation

Create and activate a virtual environment:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Install the application dependencies:

```powershell
python -m pip install fastapi "uvicorn[standard]" sqlalchemy pydantic python-dotenv pwdlib PyJWT psycopg2-binary alembic fastapi-mail email-validator
```

`requirements.txt` is currently empty, so dependency installation should use the command above until it is populated.

## Environment Configuration

Create a `.env` file in the project root:

```dotenv
DB_CONNECTION=postgresql://<user>:<password>@<host>:<port>/<database>
JWT_SECRET_KEY=<a-long-random-secret>
JWT_ALGORITHM=HS256
EXPIRATION_TIME=60
```

Environment variables:

| Variable | Purpose |
| --- | --- |
| `DB_CONNECTION` | PostgreSQL SQLAlchemy connection URL |
| `JWT_SECRET_KEY` | Secret used to sign and verify JWTs |
| `JWT_ALGORITHM` | JWT signing algorithm, such as `HS256` |
| `EXPIRATION_TIME` | Access token lifetime in hours |

The `.env` file is ignored by Git. Never commit database credentials or JWT secrets.

The current email configuration in `src/utils/mail.py` contains SMTP settings. Replace it with environment-based configuration before deploying or sharing the project.

## Database Setup

The application calls `Base.metadata.create_all(engine)` during startup, so it attempts to create missing tables. Alembic is also configured for managed schema migrations.

Apply the existing migrations:

```powershell
alembic upgrade head
```

Create a migration after changing SQLAlchemy models:

```powershell
alembic revision --autogenerate -m "describe schema change"
```

## Running the API

From the project root:

```powershell
uvicorn main:app --reload
```

The API will be available at `http://127.0.0.1:8000`.

Interactive documentation:

- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

## API Endpoints

### General

| Method | Endpoint | Description |
| --- | --- | --- |
| `GET` | `/` | Welcome response |
| `GET` | `/health` | Health check |

### Users

| Method | Endpoint | Description |
| --- | --- | --- |
| `POST` | `/user/register` | Register a user and queue a confirmation email |
| `POST` | `/user/login` | Authenticate and receive a JWT |
| `GET` | `/user/is_auth` | Verify the authenticated user |

Example registration body:

```json
{
  "name": "Example User",
  "username": "example",
  "password": "a-strong-password",
  "email": "example@example.com"
}
```

Example login body:

```json
{
  "username": "example",
  "password": "a-strong-password"
}
```

### Tasks

All task endpoints require the authenticated user. Send the JWT as a bearer token:

```text
Authorization: Bearer <token>
```

| Method | Endpoint | Description |
| --- | --- | --- |
| `POST` | `/tasks/create` | Create a task |
| `GET` | `/tasks/all_tasks` | List tasks owned by the authenticated user |
| `GET` | `/tasks/one_task/{task_id}` | Get a task by ID |
| `PUT` | `/tasks/update_task/{task_id}` | Update an owned task |
| `DELETE` | `/tasks/delete_task/{task_id}` | Delete an owned task |

Example task body:

```json
{
  "title": "Complete project",
  "description": "Finish the FastAPI backend",
  "is_completed": false
}
```

## Testing

There is currently no test suite or test configuration in this repository. Use the Swagger UI or an API client to exercise endpoints during development.
