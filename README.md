# First Full Stack Website

This project combines a React + Vite frontend with a Flask backend for a simple full-stack web application.

## Project structure

- frontend/: React application built with Vite
- backend/: Flask API and database configuration

## Getting started

### Backend

```bash
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install flask flask_sqlalchemy flask_cors
python main.py
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

## Notes

- Keep secrets and local environment values in environment variables and never commit .env files.
- Local virtual environments, build output, and database files are ignored by git.
