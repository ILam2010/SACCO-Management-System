# Demo Setup

1. Install Python 3.12 or newer.
2. Create `.venv` and install `requirements.txt`.
3. Copy `.env.example` to `.env` and replace the development secret.
4. Run `manage.py migrate`.
5. Run `manage.py createsuperuser`.
6. Start the server with `manage.py runserver 0.0.0.0:8000`.
7. Demonstrate `/` first, then `/admin/`.

## Shared configuration

Environment variables in `.env.example` are the coordinated configuration
contract. Any database, URL-prefix, authentication, or cross-module setting
must be reviewed with every affected module owner before merging.
