# SACCO Management System

Django-based integration scaffold for members, accounts, savings, shares, loans,
repayments, and reporting.

## Local setup

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
cp .env.example .env
.venv/bin/python manage.py migrate
.venv/bin/python manage.py createsuperuser
.venv/bin/python manage.py runserver
```

Open `http://127.0.0.1:8000/` for the service status and
`http://127.0.0.1:8000/admin/` for administration.

For production, set `DJANGO_SECRET_KEY`, `DJANGO_DEBUG=False`, and
`DJANGO_ALLOWED_HOSTS` in the environment or `.env`.

Database setup is documented in [`docs/DATABASE_SETUP.md`](docs/DATABASE_SETUP.md).

## Validation

```bash
.venv/bin/python manage.py check
.venv/bin/python manage.py makemigrations --check --dry-run
.venv/bin/python manage.py test
```
