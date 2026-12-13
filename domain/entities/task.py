from dataclasses import dataclass, field
from uuid import uuid4
from domain.exceptions import DomainError


@dataclass
class Task:
    title: str
    description: str = ""
    status: str = "pendiente"
    id: str = field(default_factory=lambda: str(uuid4())[:8])

    def __post_init__(self):
        self.title = self.title.strip()
        self.description = self.description.strip()
        if not self.title:
            raise DomainError("El título de la tarea es obligatorio.")
        if self.status not in ("pendiente", "completada"):
            raise DomainError("El estado solo puede ser 'pendiente' o 'completada'.")

    def change_status(self):
        self.status = "completada" if self.status == "pendiente" else "pendiente"

    def update_data(self, title: str, description: str):
        clean_title = title.strip()
        if not clean_title:
            raise DomainError("El nuevo título no puede estar vacío.")
        self.title = clean_title
        self.description = description.strip()
