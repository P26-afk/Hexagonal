from application.ports.output_ports import TaskRepositoryOutputPort
from domain.entities.task import Task


class InMemoryTaskRepository(TaskRepositoryOutputPort):
    def __init__(self):
        self._storage: dict[str, Task] = {}

    def save(self, task: Task) -> None:
        self._storage[task.id] = task

    def get_all(self) -> list[Task]:
        return list(self._storage.values())

    def find_by_id(self, task_id: str) -> Task | None:
        return self._storage.get(task_id)

    def delete(self, task_id: str) -> None:
        self._storage.pop(task_id, None)
