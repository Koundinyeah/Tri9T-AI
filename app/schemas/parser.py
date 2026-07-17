from pydantic import BaseModel
from typing import List, Optional, Dict, Any

class ParsedNode(BaseModel):
    node_type: str # 'heading', 'paragraph', 'list', 'table'
    content: str
    level: Optional[int] = None
    order_index: int
    metadata: Dict[str, Any] = {}
