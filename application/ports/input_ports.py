from abc import ABC, abstractmethod
from domain.entities.task import Task


class TaskManagementInputPort(ABC):
    @abstractmethod
    def register_task(self, title: str, description: str = "") -> Task:
        pass

    @abstractmethod
    def get_tasks(self) -> list[Task]:
        pass

    @abstractmethod
    def toggle_task_status(self, task_id: str) -> Task:
        pass

    @abstractmethod
    def update_task(self, task_id: str, title: str, description: str) -> Task:
        pass

    @abstractmethod
    def delete_task(self, task_id: str) -> None:
        pass
