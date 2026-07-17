from pydantic import BaseModel, Field
from typing import List, Optional, Any, Dict
from datetime import datetime

class NodeResponse(BaseModel):
    id: int
    version_id: int
    parent_id: Optional[int]
    node_type: str
    level: Optional[int]
    content: str
    content_hash: str
    order_index: int
    
    class Config:
        from_attributes = True

class HierarchicalNodeResponse(NodeResponse):
    children: List['HierarchicalNodeResponse'] = []

class DocumentVersionResponse(BaseModel):
    id: int
    document_id: int
    version_number: int
    created_at: datetime
    
    class Config:
        from_attributes = True

class DocumentResponse(BaseModel):
    id: int
    filename: str
    title: Optional[str]
    created_at: datetime
    updated_at: Optional[datetime]
    versions: List[DocumentVersionResponse] = []
    
    class Config:
        from_attributes = True

class SelectionResponse(BaseModel):
    id: int
    name: str
    created_at: datetime
    
    class Config:
        from_attributes = True
