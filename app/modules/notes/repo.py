from typing import List, Optional
from sqlalchemy.orm import Session
from sqlalchemy import select

from app.modules.notes.models import Note


def list_notes(db: Session) -> List[Note]:
    return db.execute(select(Note)).scalars().all()

def get_note(db: Session, note_id: int) -> Optional[Note]:
    return db.get(Note, note_id)

def create_note(db: Session, *, title: str, content: str) -> Note:
    note = Note(title=title, content=content)
    db.add(note)
    db.commit()
    db.refresh(note)
    return note

def update_note(db: Session, note: Note, *, title: str, content: str) -> Note:
    note.title = title
    note.content = content
    db.commit()
    db.refresh(note)
    return note

def patch_note(db: Session, note: Note, **changes) -> Note:
    for k, v in changes.items():
        setattr(note, k, v)
    db.commit()
    db.refresh(note)
    return note

def delete_note(db: Session, note: Note) -> None:
    db.delete(note)
    db.commit()
