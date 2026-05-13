from __future__ import annotations
from typing import List

from flask_api.application.dtos import CreateNoteDTO, NoteDTO
from flask_api.domain.entities import Note, NoteId
from flask_api.domain.repositories import NoteRepository


class NoteService:
    def __init__(self, repository: NoteRepository) -> None:
        self.repository = repository

    def create_note(self, data: CreateNoteDTO) -> NoteDTO:
        note = Note(
            id=NoteId.new(),
            title=data.title.strip(),
            content=data.content.strip(),
        )
        self.repository.add(note)
        return self._to_dto(note)

    def list_notes(self) -> List[NoteDTO]:
        return [self._to_dto(note) for note in self.repository.list()]

    @staticmethod
    def _to_dto(note: Note) -> NoteDTO:
        return NoteDTO(id=str(note.id), title=note.title, content=note.content)
