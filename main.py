from application.services.task_service import TaskService
from infrastructure.adapters.input.console_adapter import ConsoleAdapter
from infrastructure.adapters.output.memory_repository import InMemoryTaskRepository


def main():
    repository = InMemoryTaskRepository()
    service = TaskService(repository)
    console = ConsoleAdapter(service)
    console.start()


if __name__ == "__main__":
    main()
