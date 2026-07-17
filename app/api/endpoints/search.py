from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from typing import List

from app.core.database import get_db
from app.services.search_service import SearchService
from app.schemas.document import NodeResponse

router = APIRouter()

@router.get("/", response_model=List[NodeResponse])
def search_nodes(
    q: str = Query(..., description="Search query"),
    version_id: int = Query(None, description="Filter by version ID"),
    limit: int = 20,
    offset: int = 0,
    db: Session = Depends(get_db)
):
    service = SearchService(db)
    return service.search(query=q, version_id=version_id, limit=limit, offset=offset)
