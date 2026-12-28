from abc import ABC, abstractmethod


class TaskRepository(ABC):
    @abstractmethod
    def add(self, task): ...

    @abstractmethod
    def get(self, task_id): ...

    @abstractmethod
    def list(self): ...

    @abstractmethod
    def update(self, task): ...

    @abstractmethod
    def delete(self, task_id): ...
