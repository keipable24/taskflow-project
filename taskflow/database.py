import sqlite3
from contextlib import closing
from taskflow.models import Task
from taskflow.repositories import TaskRepository


class SQLiteTaskRepository(TaskRepository):
    def __init__(self, path):
        self.path = str(path)
        with closing(self.connect()) as db, db:
            db.execute("""CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT NOT NULL DEFAULT '',
                priority TEXT NOT NULL,
                completed INTEGER NOT NULL DEFAULT 0,
                created_at TEXT NOT NULL
            )""")

    def connect(self):
        db = sqlite3.connect(self.path)
        db.row_factory = sqlite3.Row
        return db

    @staticmethod
    def from_row(row):
        if row is None:
            return None
        return Task(id=row["id"], title=row["title"],
                    description=row["description"], priority=row["priority"],
                    completed=bool(row["completed"]), created_at=row["created_at"])

    def add(self, task):
        with closing(self.connect()) as db, db:
            cur = db.execute(
                "INSERT INTO tasks(title, description, priority, completed, created_at) "
                "VALUES (?, ?, ?, ?, ?)",
                (task.title, task.description, task.priority, task.completed, task.created_at))
            task.id = cur.lastrowid
        return task

    def get(self, task_id):
        with closing(self.connect()) as db:
            return self.from_row(db.execute(
                "SELECT * FROM tasks WHERE id = ?", (task_id,)).fetchone())

    def list(self):
        with closing(self.connect()) as db:
            return [self.from_row(row) for row in db.execute(
                "SELECT * FROM tasks ORDER BY id DESC").fetchall()]

    def update(self, task):
        with closing(self.connect()) as db, db:
            cur = db.execute("UPDATE tasks SET title=?, description=?, priority=?, "
                             "completed=?, created_at=? WHERE id=?",
                             (task.title, task.description, task.priority,
                              task.completed, task.created_at, task.id))
            if cur.rowcount == 0:
                raise LookupError("Task tidak ditemukan.")
        return task

    def delete(self, task_id):
        with closing(self.connect()) as db, db:
            return db.execute("DELETE FROM tasks WHERE id=?", (task_id,)).rowcount > 0
