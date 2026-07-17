from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import List

from app.core.database import get_db
from app.models.document import Node
from app.services.llm_service import LLMService
from app.core.config import settings

router = APIRouter()

class QAResponse(BaseModel):
    question: str
    answer: str

@router.get("/qa/{node_id}", response_model=List[QAResponse])
def generate_node_qa(node_id: int, db: Session = Depends(get_db)):
    if not settings.LLM_API_KEY:
        return [{"question": "Mock Question", "answer": "Mock Answer. Provide LLM_API_KEY to use real generation."}]
        
    node = db.query(Node).filter(Node.id == node_id).first()
    if not node:
        raise HTTPException(status_code=404, detail="Node not found")
        
    service = LLMService()
    try:
        return service.generate_qa(node.content)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
