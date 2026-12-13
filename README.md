# Sistema de Gestión de Tareas - Arquitectura Hexagonal

Aplicación de consola desarrollada en Python aplicando el patrón de Puertos y Adaptadores (Arquitectura Hexagonal).

## Estructura
- `domain/`: Entidad `Task` y excepciones de negocio (`DomainError`). Sin dependencias externas.
- `application/`: Puertos de entrada/salida (`ports/`) y casos de uso (`services/task_service.py`).
- `infrastructure/`: Adaptador de entrada por consola (`console_adapter.py`) y repositorio en memoria (`memory_repository.py`).
- `main.py`: Inyección de dependencias y arranque de la aplicación.

## Ejecución
1. Clonar el repositorio y entrar a la carpeta:
   ```bash
   git clone <[url-del-repositorio](https://github.com/P26-afk/Hexagonal)>
   cd Hexagonal
   ```
2. Ejecutar la aplicación:
   ```bash
   python main.py
   ```
