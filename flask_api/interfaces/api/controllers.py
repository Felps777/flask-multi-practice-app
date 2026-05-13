from flask import Blueprint, jsonify, request

from flask_api.application.dtos import CreateNoteDTO
from flask_api.application.use_cases import NoteService
from flask_api.domain.repositories import NoteRepository


def create_notes_blueprint(repository: NoteRepository) -> Blueprint:
    service = NoteService(repository)
    blueprint = Blueprint("notes", __name__, url_prefix="/notes")

    @blueprint.route("", methods=["POST"])
    def create_note() -> tuple[dict, int]:
        payload = request.get_json(silent=True) or {}
        title = (payload.get("title") or "").strip()
        content = (payload.get("content") or "").strip()

        if not title or not content:
            return {"error": "title and content are required"}, 400

        note = service.create_note(CreateNoteDTO(title=title, content=content))
        return {"note": note.__dict__}, 201

    @blueprint.route("", methods=["GET"])
    def list_notes() -> tuple[dict, int]:
        notes = service.list_notes()
        return {"notes": [note.__dict__ for note in notes]}, 200

    return blueprint
