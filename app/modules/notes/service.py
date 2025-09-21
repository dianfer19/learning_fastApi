from sqlalchemy.orm import Session
from fastapi import HTTPException
from . import repo
from .schemas import NoteCreate, NoteUpdate

def create_note_svc(db: Session, data: NoteCreate):
    return repo.create_note(db, title=data.title, content=data.content)

def get_note_or_404(db: Session, note_id: int):
    note = repo.get_note(db, note_id)
    if not note:
        raise HTTPException(status_code=404, detail="Nota no encontrada")
    return note

def update_note_svc(db: Session, note_id: int, data: NoteCreate):
    note = get_note_or_404(db, note_id)
    return repo.update_note(db, note, title=data.title, content=data.content)

def patch_note_svc(db: Session, note_id: int, data: NoteUpdate):
    note = get_note_or_404(db, note_id)
    changes = {k: v for k, v in data.model_dump(exclude_unset=True).items()}
    return repo.patch_note(db, note, **changes)

def delete_note_svc(db: Session, note_id: int):
    note = get_note_or_404(db, note_id)
    repo.delete_note(db, note)
