import os
from flask import Flask, flash, redirect, render_template, request, url_for
from taskflow.database import SQLiteTaskRepository
from taskflow.services import TaskService


def create_app(database_path=None):
    app = Flask(__name__)
    app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY") or os.urandom(32)
    path = database_path or os.environ.get("TASKFLOW_DB", "taskflow.sqlite3")
    service = TaskService(SQLiteTaskRepository(path))

    @app.get("/")
    def index():
        status = request.args.get("status", "all")
        try:
            tasks = service.list_tasks(status)
        except ValueError as exc:
            flash(str(exc), "error")
            status, tasks = "all", service.list_tasks()
        return render_template("index.html", tasks=tasks, status=status)

    @app.post("/tasks")
    def create_task():
        try:
            service.create_task(request.form.get("title", ""),
                                request.form.get("description", ""),
                                request.form.get("priority", "medium"))
            flash("Task berhasil ditambahkan.", "success")
        except ValueError as exc:
            flash(str(exc), "error")
        return redirect(url_for("index"))

    @app.post("/tasks/<int:task_id>/toggle")
    def toggle_task(task_id):
        try:
            service.toggle_task(task_id)
            flash("Status berhasil diubah.", "success")
        except LookupError as exc:
            flash(str(exc), "error")
        return redirect(url_for("index"))

    @app.post("/tasks/<int:task_id>/delete")
    def delete_task(task_id):
        try:
            service.delete_task(task_id)
            flash("Task berhasil dihapus.", "success")
        except LookupError as exc:
            flash(str(exc), "error")
        return redirect(url_for("index"))

    return app


if __name__ == "__main__":
    create_app().run()
