import pytest

from taskflow.repositories import TaskRepository
from taskflow.services import TaskService
from taskflow.database import SQLiteTaskRepository
from taskflow.models import Task


class MinimalFakeRepository(TaskRepository):
    """Implementasi in-memory yang hanya menyediakan kontrak repository."""

    def __init__(self):
        self.items = {}
        self.next_id = 1

    def add(self, task):
        task.id = self.next_id
        self.items[task.id] = task
        self.next_id += 1
        return task

    def get(self, task_id):
        return self.items.get(task_id)

    def list(self):
        return list(self.items.values())

    def update(self, task):
        if task.id not in self.items:
            raise LookupError("Task tidak ditemukan.")
        self.items[task.id] = task
        return task

    def delete(self, task_id):
        return self.items.pop(task_id, None) is not None


def test_repository_is_abstract():
    with pytest.raises(TypeError):
        TaskRepository()


def test_lsp_sqlite_repository_satisfies_service_contract(tmp_path):
    repo = SQLiteTaskRepository(tmp_path / "lsp.sqlite3")
    service = TaskService(repo)

    task = service.create_task("Task LSP", priority="high")
    assert task.id is not None
    assert service.list_tasks() == [task]

    updated = service.toggle_task(task.id)
    assert updated.completed is True
    assert len(service.list_tasks("completed")) == 1
    assert service.list_tasks("completed")[0].completed is True

    assert repo.delete(task.id) is True
    assert service.list_tasks() == []


def test_isp_service_needs_only_repository_contract():
    repo = MinimalFakeRepository()
    assert not hasattr(repo, "connect")
    assert not hasattr(repo, "cursor")
    assert not hasattr(repo, "commit")

    service = TaskService(repo)
    task = service.create_task("Task ISP")
    assert service.list_tasks() == [task]
    assert service.toggle_task(task.id).completed is True
    assert repo.delete(task.id) is True


def test_update_contract_rejects_missing_item():
    repo = MinimalFakeRepository()
    missing = Task.new("Tidak ada")
    missing.id = 999
    with pytest.raises(LookupError):
        repo.update(missing)
