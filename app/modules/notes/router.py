from typing import List
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from ...db.session import get_db
from .schemas import NoteCreate, NoteUpdate, NoteOut
from . import service as svc

router = APIRouter(prefix="/notes", tags=["notes"])

@router.get("", response_model=List[NoteOut])
def list_notes(db: Session = Depends(get_db)):
    return svc.repo.list_notes(db)

@router.post("", response_model=NoteOut, status_code=status.HTTP_201_CREATED)
def create_note(note_in: NoteCreate, db: Session = Depends(get_db)):
    return svc.create_note_svc(db, note_in)

@router.get("/{note_id}", response_model=NoteOut)
def get_note(note_id: int, db: Session = Depends(get_db)):
    return svc.get_note_or_404(db, note_id)

@router.put("/{note_id}", response_model=NoteOut)
def update_note(note_id: int, note_in: NoteCreate, db: Session = Depends(get_db)):
    return svc.update_note_svc(db, note_id, note_in)

@router.patch("/{note_id}", response_model=NoteOut)
def patch_note(note_id: int, note_in: NoteUpdate, db: Session = Depends(get_db)):
    return svc.patch_note_svc(db, note_id, note_in)

@router.delete("/{note_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_note(note_id: int, db: Session = Depends(get_db)):
    svc.delete_note_svc(db, note_id)
    return
