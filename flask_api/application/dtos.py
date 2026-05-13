from dataclasses import dataclass


@dataclass
class CreateNoteDTO:
    title: str
    content: str


@dataclass
class NoteDTO:
    id: str
    title: str
    content: str
