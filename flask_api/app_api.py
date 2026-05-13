from flask import Flask

from flask_api.infrastructure.repositories import InMemoryNoteRepository
from flask_api.interfaces.api.routes import register_routes


def create_app() -> Flask:
    repository = InMemoryNoteRepository()
    app = Flask(__name__)
    register_routes(app, repository)
    return app


app = create_app()


if __name__ == "__main__":
    app.run(debug=True)

