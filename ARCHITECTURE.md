# Architecture Document

## Overview

This project is a simple Flask REST practice app organized with a package-based structure and a lightweight Domain-Driven Design (DDD) style.

The current implementation is intentionally small, with a single domain entity (`Note`) and two API methods (`POST /notes` and `GET /notes`). The code is separated into layers so business logic and persistence are isolated from HTTP transport.

## Project layout

```
flask-multi-practice-app/
├── README.md
├── ARCHITECTURE.md
├── run.py
├── .gitignore
├── flask_api/
│   ├── __init__.py
│   ├── __main__.py
│   ├── app_api.py
│   ├── domain/
│   │   ├── entities.py
│   │   └── repositories.py
│   ├── application/
│   │   ├── dtos.py
│   │   └── use_cases.py
│   ├── infrastructure/
│   │   └── repositories.py
│   └── interfaces/
│       └── api/
│           ├── controllers.py
│           └── routes.py
```

## Main components

### `run.py`

- The root process launcher.
- Imports `create_app()` from the `flask_api` package.
- Starts the Flask server from the project root, so Python resolves `flask_api` as a package.

### `flask_api/app_api.py`

- Defines the Flask app factory function `create_app()`.
- Creates a concrete repository implementation: `InMemoryNoteRepository`.
- Registers routes using `register_routes()`.
- Exposes `app` for direct execution when the package is imported.

### `flask_api/__main__.py`

- Allows running the app as a module with `python -m flask_api`.
- Also delegates startup to the package-level factory.

## Layered architecture

### Domain layer (`flask_api/domain`)

- `entities.py`
  - Defines `Note` and `NoteId`.
  - `Note` is the core business object.
  - `NoteId` encapsulates a UUID identifier for each note.

- `repositories.py`
  - Defines `NoteRepository` as an abstract interface.
  - This interface is the boundary between domain logic and persistence.

### Application layer (`flask_api/application`)

- `dtos.py`
  - Defines `CreateNoteDTO` for incoming request data.
  - Defines `NoteDTO` for outgoing response data.

- `use_cases.py`
  - Contains `NoteService`, the application service performing use cases.
  - `NoteService` depends on `NoteRepository` and does not depend on Flask.
  - Methods:
    - `create_note(data: CreateNoteDTO) -> NoteDTO`
    - `list_notes() -> List[NoteDTO]`

### Infrastructure layer (`flask_api/infrastructure`)

- `repositories.py`
  - Implements `InMemoryNoteRepository`.
  - Stores notes in memory using a Python list.
  - Implements `add(note: Note)` and `list()`.

### Interface layer (`flask_api/interfaces/api`)

- `controllers.py`
  - Defines the Flask blueprint for the `/notes` endpoints.
  - Receives HTTP requests and maps them to application DTOs.
  - Returns JSON responses.

- `routes.py`
  - Registers the blueprint on the Flask app.
  - Adds a simple health check route at `/`.

## Technical flow

### Request flow for `POST /notes`

1. Client sends a JSON payload to `POST /notes`.
2. Flask receives the request and dispatches it to `create_note()` in `controllers.py`.
3. The controller parses JSON and builds `CreateNoteDTO`.
4. The controller creates `NoteService(repository)` and calls `service.create_note(dto)`.
5. `NoteService.create_note()`:
   - creates a new `Note` entity with `NoteId.new()`
   - trims `title` and `content`
   - calls `repository.add(note)`
   - converts the `Note` entity to `NoteDTO`
6. Controller returns a JSON response with the created note and HTTP status `201`.

### Request flow for `GET /notes`

1. Client sends a GET request to `/notes`.
2. Flask dispatches the request to `list_notes()` in `controllers.py`.
3. The controller creates `NoteService(repository)` and calls `service.list_notes()`.
4. `NoteService.list_notes()` reads all notes from the repository.
5. Each `Note` entity is converted into a `NoteDTO`.
6. The controller returns a JSON response containing a list of notes and HTTP status `200`.

## Entity and model relationships

- `Note` is the domain entity representing a single note.
- `NoteId` is a value object that wraps a generated UUID.
- `NoteRepository` is an abstract interface in the domain layer.
- `InMemoryNoteRepository` is a concrete infrastructure implementation of that interface.
- `CreateNoteDTO` and `NoteDTO` are application-layer data transfer objects used to decouple internal entities from HTTP payloads.

### Relationship summary

- `controllers.py` depends on `NoteService` and `CreateNoteDTO`.
- `NoteService` depends on `NoteRepository`, but not on Flask.
- `InMemoryNoteRepository` depends on the domain entity `Note` and implements `NoteRepository`.
- `app_api.py` wires the repository implementation into the interface layer.

## Why this structure works

- The domain layer remains independent of Flask and HTTP.
- The application layer contains use case logic and DTO conversion.
- The infrastructure layer can be swapped without changing controllers or services.
- The interface layer is responsible only for HTTP request/response handling.

## Current program entry points

- `run.py` is the recommended origin for local execution.
- `python -m flask_api` also works because `flask_api` is a package.
- `flask_api/app_api.py` is the package factory and should not be run directly from inside the package if package imports are used.

## Example of current API methods

### `POST /notes`

Request JSON:

```json
{
  "title": "First note",
  "content": "Hello DDD"
}
```

Response JSON:

```json
{
  "note": {
    "id": "<uuid>",
    "title": "First note",
    "content": "Hello DDD"
  }
}
```

### `GET /notes`

Response JSON:

```json
{
  "notes": [
    {
      "id": "<uuid>",
      "title": "First note",
      "content": "Hello DDD"
    }
  ]
}
```

## Next steps for this practice app

- Add a persistent repository implementation (SQLite or a file-based store).
- Add tests for the domain, application, and controller layers.
- Add more domain entities and richer business rules.
- Add validation and error handling to the application layer instead of only in the controller layer.
