from __future__ import annotations
from abc import ABC, abstractmethod
from typing import Sequence

from flask_api.domain.entities import Note


class NoteRepository(ABC):
    @abstractmethod
    def add(self, note: Note) -> None:
        raise NotImplementedError

    @abstractmethod
    def list(self) -> Sequence[Note]:
        raise NotImplementedError
