from application.ports.input_ports import TaskManagementInputPort
from application.ports.output_ports import TaskRepositoryOutputPort
from domain.entities.task import Task
from domain.exceptions import TaskNotFoundError


class TaskService(TaskManagementInputPort):
    def __init__(self, repository: TaskRepositoryOutputPort):
        self.repository = repository

    def register_task(self, title: str, description: str = "") -> Task:
        task = Task(title=title, description=description)
        self.repository.save(task)
        return task

    def get_tasks(self) -> list[Task]:
        return self.repository.get_all()

    def toggle_task_status(self, task_id: str) -> Task:
        task = self._get_existing(task_id)
        task.change_status()
        self.repository.save(task)
        return task

    def update_task(self, task_id: str, title: str, description: str) -> Task:
        task = self._get_existing(task_id)
        task.update_data(title, description)
        self.repository.save(task)
        return task

    def delete_task(self, task_id: str) -> None:
        task = self._get_existing(task_id)
        self.repository.delete(task.id)

    def _get_existing(self, task_id: str) -> Task:
        task = self.repository.find_by_id(task_id.strip())
        if not task:
            raise TaskNotFoundError(f"No se encontró la tarea con ID '{task_id}'.")
        return task
