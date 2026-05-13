# Flask Multi Practice App

A small Flask project scaffolded using domain-driven design (DDD) principles.

## Project overview

This repository contains a minimal Flask application with a DDD-inspired package layout.
The goal is to keep business logic separate from Flask HTTP handling and infrastructure concerns.

## Repository structure

- `flask_api/`
  - `app_api.py` - Flask application factory and entrypoint
  - `domain/` - business entities and repository abstractions
  - `application/` - use cases and DTOs for application behavior
  - `infrastructure/` - concrete adapters, such as the in-memory repository
  - `interfaces/api/` - Flask controllers and route registration

## DDD concepts used

- `domain/` contains the pure domain model and abstractions
- `application/` orchestrates use cases and converts domain objects to DTOs
- `infrastructure/` implements external concerns (persistence, adapters)
- `interfaces/` handles HTTP transport and request/response mapping

## Getting started

### Prerequisites

- Python 3.10+ (or a supported version)
- `pip` package manager

### Install dependencies

From the project root:

```bash
pip install Flask Flask-RESTful
```

### Run the app

From the project root, use the provided launcher script:

```bash
python run.py
```

Or run the package as a module:

```bash
python -m flask_api
```

The app will start on `http://127.0.0.1:5000` by default.

### Backend UI

A templated backend UI is available at:

- `http://127.0.0.1:5000/`

The UI uses Flask templates to render the note list and note creation form.

A small health check is also available at:

- `http://127.0.0.1:5000/health`

## API endpoints

- `GET /` - health check
- `POST /notes` - create a note
- `GET /notes` - list all notes

### Example request

```bash
curl -X POST http://127.0.0.1:5000/notes \
  -H "Content-Type: application/json" \
  -d '{"title": "First note", "content": "Hello DDD"}'
```

## Notes

- The current persistence adapter is an in-memory repository for demonstration purposes.
- The application is intentionally small to show how DDD layering can be applied without heavy frameworks.

## Future improvements

- Add persistence using SQLite, PostgreSQL, or another database
- Add unit tests for domain, application, and interface layers
- Add validation and error handling in the application layer
- Add more bounded contexts and richer domain logic

## Project commands

```bash
python -m py_compile flask_api/app_api.py flask_api/domain/entities.py flask_api/domain/repositories.py \
  flask_api/application/dtos.py flask_api/application/use_cases.py flask_api/infrastructure/repositories.py \
  flask_api/interfaces/api/controllers.py flask_api/interfaces/api/routes.py
```

This command verifies that the project files compile successfully.
