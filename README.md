# Django Todo

Minimal Django todo app (HTML + CSS + Django, SQLite).

## Run with Docker

```bash
git clone https://github.com/Aminovich7/todo-django.git
cd todo-django
docker compose up --build -d
```

The app runs on `http://localhost:8000`. The database and migrations are set up automatically.

To use a different port, change the first number in `docker-compose.yml` (e.g. `"9000:8000"` → `http://localhost:9000`), then run `docker compose up -d`.

### Useful commands

```bash
docker compose ps          # status
docker compose logs -f     # logs
docker compose down        # stop (todos are kept)

# update to the latest code
git pull
docker compose up --build -d
```
