from __future__ import annotations
from dataclasses import dataclass
import uuid


@dataclass(frozen=True)
class NoteId:
    value: str

    @classmethod
    def new(cls) -> "NoteId":
        return cls(str(uuid.uuid4()))

    def __str__(self) -> str:
        return self.value


@dataclass
class Note:
    id: NoteId
    title: str
    content: str
