from fastapi import APIRouter
from app.modules.notes.router import router as notes_router


api_router = APIRouter()
api_router.include_router(notes_router)
