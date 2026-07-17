from sqlalchemy.orm import Session
from sqlalchemy import or_
from app.models.document import Node
from typing import List, Optional

class SearchService:
    def __init__(self, db: Session):
        self.db = db

    def search(self, query: str, document_id: Optional[int] = None, version_id: Optional[int] = None, limit: int = 20, offset: int = 0):
        # Base query for body search
        q = self.db.query(Node).filter(Node.content.ilike(f"%{query}%"))
        
        if version_id:
            q = q.filter(Node.version_id == version_id)
            
        return q.limit(limit).offset(offset).all()
