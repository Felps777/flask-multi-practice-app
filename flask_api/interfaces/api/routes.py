from flask import Flask

from flask_api.domain.repositories import NoteRepository
from flask_api.interfaces.api.controllers import create_notes_blueprint
from flask_api.interfaces.api.ui import create_ui_blueprint


def register_routes(app: Flask, repository: NoteRepository) -> None:
    app.register_blueprint(create_ui_blueprint(repository))
    app.register_blueprint(create_notes_blueprint(repository))
    app.add_url_rule("/health", endpoint="healthcheck", view_func=lambda: "OK", methods=["GET"])
