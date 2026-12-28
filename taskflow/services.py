from taskflow.models import Task
from taskflow.repositories import TaskRepository


class TaskService:
    def __init__(self, repo: TaskRepository):
        self.repo = repo

    def create_task(self, title, description="", priority="medium"):
        title = title.strip()
        if not title or len(title) > 100:
            raise ValueError("Judul wajib diisi dan maksimal 100 karakter.")
        if priority not in {"low", "medium", "high"}:
            raise ValueError("Prioritas tidak valid.")
        return self.repo.add(Task.new(title, description.strip(), priority))

    def list_tasks(self, status="all"):
        if status not in {"all", "pending", "completed"}:
            raise ValueError("Filter status tidak valid.")
        tasks = self.repo.list()
        if status == "all":
            return tasks
        return [t for t in tasks if t.completed == (status == "completed")]

    def toggle_task(self, task_id):
        task = self.repo.get(task_id)
        if task is None:
            raise LookupError("Task tidak ditemukan.")
        task.completed = not task.completed
        return self.repo.update(task)

    def delete_task(self, task_id):
        if not self.repo.delete(task_id):
            raise LookupError("Task tidak ditemukan.")
