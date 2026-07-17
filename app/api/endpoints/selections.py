from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import List

from app.core.database import get_db
from app.services.selection_service import SelectionService
from app.schemas.document import SelectionResponse

router = APIRouter()

class SelectionCreate(BaseModel):
    name: str
    node_ids: List[int]

@router.post("/", response_model=SelectionResponse)
def create_selection(req: SelectionCreate, db: Session = Depends(get_db)):
    service = SelectionService(db)
    return service.create_selection(req.name, req.node_ids)

@router.get("/{selection_id}", response_model=SelectionResponse)
def get_selection(selection_id: int, db: Session = Depends(get_db)):
    service = SelectionService(db)
    selection = service.get_selection(selection_id)
    if not selection:
        raise HTTPException(status_code=404, detail="Selection not found")
    return selection

@router.get("/{selection_id}/staleness")
def check_staleness(selection_id: int, db: Session = Depends(get_db)):
    service = SelectionService(db)
    try:
        return service.check_staleness(selection_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
