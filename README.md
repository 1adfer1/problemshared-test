# Flask Interview Prep App

Tiny Flask API to practice reviewing a pull request.

## Setup
1) Optional: `python -m venv venv && source venv/bin/activate`
2) Install deps: `pip install -r requirements.txt`
3) Run server: `flask --app app run --debug` (or `python app.py`)

## API
- `GET /health` -> `{"status": "ok"}`
- `GET /tasks` -> list seeded tasks
- `POST /tasks` with JSON `{"title": "...", "description": "..."}` -> create task
- `GET /tasks/<id>` -> returns one task
- `DELETE /tasks/<id>` -> remove task
- `POST /tasks/bulk-complete` with optional JSON `{"ids": [1,2,3]}` -> mark tasks done. If `ids` is omitted, completes everything.

## Review Exercise
The `feature/bulk-complete` branch contains a deliberately flawed implementation. Review `git diff main...feature/bulk-complete` and note bugs, risks, and missing tests. A quick checklist is in `notes/pr-review.md`.
