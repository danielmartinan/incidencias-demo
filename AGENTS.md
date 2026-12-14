# AGENTS.md

## Proyecto
API REST de incidencias del aula. La especificación está en `spec.md`: léela antes de cualquier tarea y no implementes nada que no esté en ella.

## Stack
- Python 3.13, FastAPI, pydantic, pytest. Linter: ruff.
- Datos en memoria (una lista o un diccionario). Sin base de datos.

## Estructura
- `app/main.py`: la API.
- `tests/`: los tests con pytest.

## Comandos
- Tests: `pytest -q`
- Linter: `ruff check .`

## Normas
- No añadas dependencias sin preguntar antes.
- No modifiques ni borres nada en `tests/` salvo que te lo pida explícitamente.
- Nunca leas, crees ni modifiques ficheros `.env` ni escribas claves en el código.
- Haz cambios pequeños y explica qué ficheros has tocado.
- Código y comentarios en español; nombres de variables en español sin tildes.
