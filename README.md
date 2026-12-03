# Django Todo

Minimal Django todo app (HTML + CSS + Django, SQLite). Built as a dummy project for deployment practice.

## Deploy with Docker (e.g. on a VPS)

Requirements: `git` and Docker with the Compose plugin (`docker compose version` should work).

```bash
git clone https://github.com/Aminovich7/todo-django.git
cd todo-django
docker compose up --build -d
```

Open `http://<server-ip>:8000`

That's it: the container creates the SQLite database, runs migrations and starts gunicorn automatically.
`-d` runs it in the background, so it keeps running after you close your SSH session, and it
restarts automatically after a crash or server reboot.

If you use a cloud firewall (AWS security group, DigitalOcean firewall, etc.), allow inbound TCP port `8000`.

### Useful commands

```bash
docker compose ps                  # status
docker compose logs -f             # follow logs
docker compose down                # stop (todos are kept)
docker compose down -v             # stop AND delete all todos (removes the volume)

# update to the latest code
git pull
docker compose up --build -d
docker image prune -f              # remove old leftover images
```

Todos are stored in the `todo_data` Docker volume, so they survive rebuilds and restarts.

## Run locally without Docker

```bash
python -m venv .venv
.venv/Scripts/activate      # Windows  (Linux/macOS: source .venv/bin/activate)
pip install -r requirements.txt
python manage.py migrate
DEBUG=1 python manage.py runserver
```

## Environment variables

Set in `docker-compose.yml`.

| Variable               | Default            | Notes                                  |
|------------------------|--------------------|----------------------------------------|
| `SECRET_KEY`           | insecure dev key   | Set a real one in production           |
| `DEBUG`                | `0`                | `1` to enable debug mode               |
| `ALLOWED_HOSTS`        | `*`                | Comma-separated                        |
| `CSRF_TRUSTED_ORIGINS` | empty              | e.g. `https://todo.example.com` (only needed behind HTTPS) |
| `DATA_DIR`             | `./data`           | Where the SQLite database is stored    |
