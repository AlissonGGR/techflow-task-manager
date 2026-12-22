"""Aplicação web de gerenciamento de tarefas TechFlow."""
from itertools import count

from flask import Flask, jsonify, redirect, render_template, request, url_for

from src.critical_filter import filter_critical_tasks

PRIORITIES = ("Baixa", "Média", "Alta", "Crítica")
STATUSES = ("A Fazer", "Em Progresso", "Concluída")


def create_app(test_config=None):
    """Cria e configura a aplicação Flask."""
    app = Flask(__name__)
    app.config.update(TESTING=False)
    if test_config:
        app.config.update(test_config)

    tasks = []
    sequence = count(1)
    app.config["TASKS"] = tasks

    def validate_task(data):
        title = (data.get("title") or "").strip()
        description = (data.get("description") or "").strip()
        priority = data.get("priority", "Média")
        if not title:
            return None, "O título é obrigatório."
        if priority not in PRIORITIES:
            return None, "Prioridade inválida."
        return {
            "title": title,
            "description": description,
            "priority": priority,
        }, None

    @app.get("/")
    def index():
        critical_only = request.args.get("critical") == "1"
        visible_tasks = tasks
        if critical_only:
            visible_tasks = filter_critical_tasks(tasks)
        return render_template(
            "index.html",
            tasks=visible_tasks,
            priorities=PRIORITIES,
            statuses=STATUSES,
            critical_only=critical_only,
        )

    @app.post("/tasks")
    def create_task():
        payload = request.get_json(silent=True) or request.form
        data, error = validate_task(payload)
        if error:
            if request.is_json:
                return jsonify({"error": error}), 400
            return error, 400
        task = {
            "id": next(sequence),
            **data,
            "status": "A Fazer",
        }
        tasks.append(task)
        if request.is_json:
            return jsonify(task), 201
        return redirect(url_for("index"))

    @app.route("/tasks/<int:task_id>/status", methods=["POST", "PATCH"])
    def update_status(task_id):
        task = next((item for item in tasks if item["id"] == task_id), None)
        if task is None:
            return jsonify({"error": "Tarefa não encontrada."}), 404
        data = request.get_json(silent=True) or request.form
        status = data.get("status")
        if status not in STATUSES:
            return jsonify({"error": "Status inválido."}), 400
        task["status"] = status
        return jsonify(task)

    @app.post("/tasks/<int:task_id>/delete")
    def delete_task(task_id):
        task = next((item for item in tasks if item["id"] == task_id), None)
        if task is None:
            return jsonify({"error": "Tarefa não encontrada."}), 404
        tasks.remove(task)
        if request.is_json:
            return jsonify({"message": "Tarefa excluída."})
        return redirect(url_for("index"))

    @app.delete("/api/tasks/<int:task_id>")
    def api_delete_task(task_id):
        task = next((item for item in tasks if item["id"] == task_id), None)
        if task is None:
            return jsonify({"error": "Tarefa não encontrada."}), 404
        tasks.remove(task)
        return jsonify({"message": "Tarefa excluída."})

    @app.get("/api/tasks")
    def list_tasks():
        return jsonify(tasks)

    return app


if __name__ == "__main__":
    create_app().run(debug=True)
