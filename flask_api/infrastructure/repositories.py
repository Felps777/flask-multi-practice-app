from typing import List

from flask_api.domain.entities import Note
from flask_api.domain.repositories import NoteRepository


class InMemoryNoteRepository(NoteRepository):
    def __init__(self) -> None:
        self._notes: List[Note] = []

    def add(self, note: Note) -> None:
        self._notes.append(note)

    def list(self) -> List[Note]:
        return list(self._notes)
