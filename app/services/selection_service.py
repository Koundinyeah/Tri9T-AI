from sqlalchemy.orm import Session
from app.models.document import Selection, SelectionNode, Node, DocumentVersion
from app.versioning.matching import NodeMatcher
from pydantic import BaseModel
from typing import List

class StalenessResult(BaseModel):
    node_id: int
    status: str # 'fresh', 'modified', 'deleted'
    new_node_id: int | None = None
    explanation: str

class SelectionService:
    def __init__(self, db: Session):
        self.db = db
        self.matcher = NodeMatcher()

    def create_selection(self, name: str, node_ids: List[int]) -> Selection:
        selection = Selection(name=name)
        self.db.add(selection)
        self.db.commit()
        self.db.refresh(selection)
        
        for nid in node_ids:
            sn = SelectionNode(selection_id=selection.id, node_id=nid)
            self.db.add(sn)
        self.db.commit()
        return selection

    def get_selection(self, selection_id: int) -> Selection:
        return self.db.query(Selection).filter(Selection.id == selection_id).first()

    def check_staleness(self, selection_id: int) -> List[StalenessResult]:
        selection = self.db.query(Selection).filter(Selection.id == selection_id).first()
        if not selection:
            raise ValueError("Selection not found")
            
        results = []
        for sn in selection.selection_nodes:
            old_node = sn.node
            
            # Find the latest version of this document
            latest_version = self.db.query(DocumentVersion).filter(
                DocumentVersion.document_id == old_node.version.document_id
            ).order_by(DocumentVersion.version_number.desc()).first()
            
            if latest_version.id == old_node.version_id:
                results.append(StalenessResult(
                    node_id=old_node.id, 
                    status='fresh', 
                    explanation="Node is on the latest version."
                ))
                continue
                
            # Need to find if node exists in latest version
            latest_nodes = self.db.query(Node).filter(Node.version_id == latest_version.id).all()
            
            # 1. Exact hash match
            exact_match = next((n for n in latest_nodes if n.content_hash == old_node.content_hash), None)
            if exact_match:
                results.append(StalenessResult(
                    node_id=old_node.id, 
                    status='fresh', 
                    new_node_id=exact_match.id,
                    explanation="Exact match found in latest version."
                ))
                continue
                
            # 2. Fuzzy match
            from app.schemas.hierarchy import HierarchicalNode
            h_old = HierarchicalNode(id=str(old_node.id), node_type=old_node.node_type, content=old_node.content, order_index=old_node.order_index)
            
            fuzzy_match = None
            for n in latest_nodes:
                h_new = HierarchicalNode(id=str(n.id), node_type=n.node_type, content=n.content, order_index=n.order_index)
                if self.matcher.is_match(h_old, h_new):
                    fuzzy_match = n
                    break
                    
            if fuzzy_match:
                results.append(StalenessResult(
                    node_id=old_node.id, 
                    status='modified', 
                    new_node_id=fuzzy_match.id,
                    explanation="Node was modified in latest version."
                ))
            else:
                results.append(StalenessResult(
                    node_id=old_node.id, 
                    status='deleted', 
                    explanation="Node could not be found in latest version."
                ))
                
        return results
