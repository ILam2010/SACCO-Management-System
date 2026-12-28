# PostgreSQL Database Setup

PostgreSQL is selected when `DATABASE_URL` is set, or when `DB_NAME` is set.
The project does not require a PostgreSQL URL library: Django uses psycopg.

## Create the role and database

From a shell on the PostgreSQL server:

```bash
sudo -u postgres psql
```

Then run:

```sql
CREATE ROLE sacco_app WITH LOGIN PASSWORD 'replace-with-a-local-password';
CREATE DATABASE sacco_db OWNER sacco_app;
\q
```

Configure `.env` with either individual variables:

```dotenv
DB_NAME=sacco_db
DB_USER=sacco_app
DB_PASSWORD=replace-with-a-local-password
DB_HOST=127.0.0.1
DB_PORT=5432
```

Or set `DATABASE_URL` to a PostgreSQL connection URI (`postgresql://...`) for
the same role and database. Do not put credentials in the repository.

Do not commit `.env` or real credentials.
Set `DJANGO_SECRET_KEY` to a long, randomly generated value for every
non-development deployment. PostgreSQL configuration is mandatory when
`DJANGO_DEBUG=False`; SQLite is only accepted for local development and tests.

Apply migrations and validate the configured database:

```bash
.venv/bin/python manage.py makemigrations --check --dry-run
.venv/bin/python manage.py migrate
.venv/bin/python manage.py check
.venv/bin/python manage.py test
```

Start the demo and verify `http://127.0.0.1:8000/` and
`http://127.0.0.1:8000/health/`.

## SQLite fallback

Leave `DATABASE_URL` unset and `DB_NAME` empty to use `db.sqlite3` in the
repository root. SQLite is suitable for local development and tests; PostgreSQL
is the intended deployment database.
