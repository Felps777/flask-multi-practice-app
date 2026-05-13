from flask import Blueprint, redirect, render_template, request, url_for

from flask_api.application.dtos import CreateNoteDTO
from flask_api.application.use_cases import NoteService
from flask_api.domain.repositories import NoteRepository


def create_ui_blueprint(repository: NoteRepository) -> Blueprint:
    service = NoteService(repository)
    blueprint = Blueprint("ui", __name__)

    @blueprint.route("/")
    def home() -> str:
        notes = service.list_notes()
        return render_template("index.html", notes=notes)

    @blueprint.route("/notes/create", methods=["POST"])
    def create_note() -> str:
        title = (request.form.get("title") or "").strip()
        content = (request.form.get("content") or "").strip()

        if title and content:
            service.create_note(CreateNoteDTO(title=title, content=content))

        return redirect(url_for("ui.home"))

    return blueprint
