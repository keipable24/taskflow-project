import pytest
from taskflow.repositories import TaskRepository
from taskflow.services import TaskService


class FakeRepository(TaskRepository):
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
        self.items[task.id] = task
        return task

    def delete(self, task_id):
        return self.items.pop(task_id, None) is not None


@pytest.fixture
def service():
    return TaskService(FakeRepository())


def test_create_task_success(service):
    task = service.create_task(" Baca materi ")
    assert task.title == "Baca materi"
    assert task.completed is False
    assert task.priority == "medium"
    assert service.list_tasks() == [task]


@pytest.mark.parametrize("title", ["", "   ", "x" * 101])
def test_reject_invalid_title(service, title):
    with pytest.raises(ValueError):
        service.create_task(title)
    assert service.list_tasks() == []


def test_reject_invalid_priority(service):
    with pytest.raises(ValueError):
        service.create_task("Kerjakan laporan", priority="urgent")


def test_filter_and_toggle(service):
    a = service.create_task("A")
    b = service.create_task("B")
    assert service.toggle_task(a.id).completed is True
    assert service.list_tasks("completed") == [a]
    assert service.list_tasks("pending") == [b]
    assert service.toggle_task(a.id).completed is False
    assert len(service.list_tasks("all")) == 2


def test_invalid_filter(service):
    with pytest.raises(ValueError):
        service.list_tasks("unknown")


def test_missing_task(service):
    with pytest.raises(LookupError):
        service.toggle_task(99)
    with pytest.raises(LookupError):
        service.delete_task(99)


def test_delete(service):
    task = service.create_task("A")
    service.delete_task(task.id)
    assert service.list_tasks() == []
