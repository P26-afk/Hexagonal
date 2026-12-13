class DomainError(Exception):
    """Excepción base para errores de reglas de negocio."""


class TaskNotFoundError(DomainError):
    """Se lanza cuando no existe una tarea con el ID solicitado."""
