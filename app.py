from flask import Flask, jsonify, request


def create_app() -> Flask:
    app = Flask(__name__)

    # In-memory store; in a real app this would be a database.
    tasks = []
    next_id = {"value": 1}

    def add_task(title: str, description: str | None) -> dict:
        task = {
            "id": next_id["value"],
            "title": title,
            "description": description or "",
            "done": False,
        }
        tasks.append(task)
        next_id["value"] += 1
        return task

    # Seed a couple of starter tasks so GET /tasks is not empty.
    add_task("Set up interview prep project", "Create a simple Flask app to review.")
    add_task("Review example PR", "Practice code review talking points.")

    @app.get("/health")
    def healthcheck():
        return jsonify({"status": "ok"})

    @app.get("/tasks")
    def list_tasks():
        return jsonify({"tasks": tasks})

    @app.post("/tasks")
    def create_task():
        payload = request.get_json(silent=True) or {}
        title = (payload.get("title") or "").strip()
        description = (payload.get("description") or "").strip()
        if not title:
            return jsonify({"error": "title is required"}), 400
        task = add_task(title, description)
        return jsonify(task), 201

    @app.get("/tasks/<int:task_id>")
    def get_task(task_id: int):
        for task in tasks:
            if task["id"] == task_id:
                return jsonify(task)
        return jsonify({"error": "task not found"}), 404

    @app.delete("/tasks/<int:task_id>")
    def delete_task(task_id: int):
        idx = next((i for i, task in enumerate(tasks) if task["id"] == task_id), None)
        if idx is None:
            return jsonify({"error": "task not found"}), 404
        tasks.pop(idx)
        return "", 204

    return app


if __name__ == "__main__":
    create_app().run(debug=True)
