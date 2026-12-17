# FastAPI Todo API

A backend Todo application with user authentication and per-user todo ownership.

## Tech Stack
- FastAPI
- SQLAlchemy & PyMySQL (MySQL)
- Pydantic
- Passlib (bcrypt) & Python-JOSE (JWT)
- Python-dotenv

## Run Locally
1. Create a `.env` file with `SECRET_KEY`, `DATABASE_URL`, and `EXPRIRING_TIME`.
2. Install dependencies and start the server:
   ```bash
   uvicorn main:app --reload
