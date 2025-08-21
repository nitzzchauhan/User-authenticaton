# Django JWT Auth - Example App

This is a minimal Django project demonstrating a custom user model, registration and login APIs,
JWT-based authentication, CORS configuration, and independent static HTML frontend files
that talk to the backend using fetch() and Authorization: Bearer <token> headers.

## Quick start (development)

1. Create a Python virtualenv and activate it:
   ```bash
   python -m venv venv
   source venv/bin/activate   # on mac/linux
   venv\Scripts\activate    # on Windows (PowerShell)
   ```

2. Install requirements:
   ```bash
   pip install -r requirements.txt
   ```

3. Apply migrations:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

4. Run the development server:
   ```bash
   python manage.py runserver
   ```

5. Serve frontend files (recommended) via a simple static server (or open them after starting a static server):
   ```bash
   # from the project root
   python -m http.server 5500
   # then open http://127.0.0.1:5500/frontend/register.html
   ```

## What is included
- Django backend in `backend/` (project name: `myapp`)
- `accounts` app with custom User model (simple) and JWT auth views
- Frontend static HTML files in `frontend/` that use fetch() to call APIs
- Example settings with CORS enabled for development
- `requirements.txt`

**Note:** This project is for learning/demo. Do not use secret keys or CORS_ALLOW_ALL_ORIGINS=True in production.
