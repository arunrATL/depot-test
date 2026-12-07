from __future__ import annotations

from flask import Flask

app = Flask(__name__)


@app.get("/")
def index() -> str:
    return """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Depot Test</title>
  <style>
    body { margin: 0; min-height: 100vh; display: grid; place-items: center;
           font-family: system-ui, sans-serif; background: #f1f5f9; color: #172b4d; }
    main { margin: 1.5rem; padding: 3rem; max-width: 36rem; background: white;
           border-radius: 1rem; box-shadow: 0 8px 32px #172b4d15; }
    h1 { margin-top: 0; }
    p { line-height: 1.6; }
    a { color: #0052cc; }
  </style>
</head>
<body>
  <main>
    <h1>Hello from Depot Test!</h1>
    <p>A simple Python web app powered by Flask and ready to run in Docker.</p>
    <a href="/health">Check app health</a>
  </main>
</body>
</html>"""


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
