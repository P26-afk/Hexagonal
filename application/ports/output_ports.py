from abc import ABC, abstractmethod
from domain.entities.task import Task


class TaskRepositoryOutputPort(ABC):
    @abstractmethod
    def save(self, task: Task) -> None:
        pass

    @abstractmethod
    def get_all(self) -> list[Task]:
        pass

    @abstractmethod
    def find_by_id(self, task_id: str) -> Task | None:
        pass

    @abstractmethod
    def delete(self, task_id: str) -> None:
        pass
