# depot-test

A basic Python web app using Flask, served by Gunicorn in Docker.

## Run locally

Requires Python 3.10 or newer.

```sh
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
flask --app app run --host 127.0.0.1 --port 8000
```

Open http://localhost:8000. The Flask server is for local development.

## Run with Docker

```sh
docker build -t depot-test .
docker run --rm -p 8000:8000 depot-test
```

The container runs Gunicorn as a non-root user on port 8000.
Press Ctrl+C to stop it.

## Endpoints

- `GET /`: welcome page.
- `GET /health`: JSON health response, `{"status": "ok"}`.

## Verify

With the app running:

```sh
curl --fail http://localhost:8000/
curl --fail http://localhost:8000/health
```
