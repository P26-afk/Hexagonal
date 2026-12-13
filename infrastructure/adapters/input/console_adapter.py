from application.ports.input_ports import TaskManagementInputPort
from domain.exceptions import DomainError


class ConsoleAdapter:
    def __init__(self, use_case: TaskManagementInputPort):
        self.use_case = use_case

    def start(self):
        options = {
            "1": self._register,
            "2": self._list,
            "3": self._change_status,
            "4": self._edit,
            "5": self._delete,
        }
        while True:
            print("\n--- GESTIÓN DE TAREAS (HEXAGONAL) ---")
            print("1. Registrar tarea")
            print("2. Consultar todas las tareas")
            print("3. Cambiar estado (pendiente / completada)")
            print("4. Editar tarea")
            print("5. Eliminar tarea")
            print("0. Salir")

            option = input("Seleccione una opción: ").strip()
            if option == "0":
                print("\n[OK] Cerrando aplicación.")
                break

            handler = options.get(option)
            if handler:
                handler()
            else:
                print("\n[ERROR] Opción inválida.")

    def _register(self):
        try:
            title = input("Título: ")
            description = input("Descripción (opcional): ")
            task = self.use_case.register_task(title, description)
            print(f"\n[OK] Tarea registrada con ID: {task.id}")
        except DomainError as err:
            print(f"\n[ERROR] {err}")

    def _list(self):
        tasks = self.use_case.get_tasks()
        if not tasks:
            print("\nNo hay tareas registradas.")
            return
        print("\nID       | Estado     | Título               | Descripción")
        print("-" * 65)
        for t in tasks:
            print(f"{t.id:<8} | {t.status:<10} | {t.title:<20} | {t.description}")

    def _change_status(self):
        try:
            task_id = input("ID de la tarea: ")
            task = self.use_case.toggle_task_status(task_id)
            print(f"\n[OK] Estado cambiado a '{task.status}'.")
        except DomainError as err:
            print(f"\n[ERROR] {err}")

    def _edit(self):
        try:
            task_id = input("ID de la tarea a editar: ")
            title = input("Nuevo título: ")
            description = input("Nueva descripción: ")
            self.use_case.update_task(task_id, title, description)
            print("\n[OK] Tarea actualizada.")
        except DomainError as err:
            print(f"\n[ERROR] {err}")

    def _delete(self):
        try:
            task_id = input("ID de la tarea a eliminar: ")
            self.use_case.delete_task(task_id)
            print("\n[OK] Tarea eliminada.")
        except DomainError as err:
            print(f"\n[ERROR] {err}")
