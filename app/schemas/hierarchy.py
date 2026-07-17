from pydantic import BaseModel
from typing import List, Optional, Any, Dict

class HierarchicalNode(BaseModel):
    id: str
    node_type: str
    content: str
    level: Optional[int] = None
    order_index: int
    metadata: Dict[str, Any] = {}
    children: List['HierarchicalNode'] = []
