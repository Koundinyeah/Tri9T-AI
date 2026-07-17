from rapidfuzz import fuzz
from app.schemas.hierarchy import HierarchicalNode
from typing import Dict
from app.versioning.hashing import normalize_text, compute_content_hash

class NodeMatcher:
    def __init__(self, similarity_threshold: float = 85.0):
        self.similarity_threshold = similarity_threshold

    def is_match(self, node_a: HierarchicalNode, node_b: HierarchicalNode) -> bool:
        if node_a.node_type != node_b.node_type:
            return False
            
        hash_a = compute_content_hash(node_a.content)
        hash_b = compute_content_hash(node_b.content)
        
        if hash_a == hash_b:
            return True
            
        similarity = fuzz.token_sort_ratio(
            normalize_text(node_a.content),
            normalize_text(node_b.content)
        )
        
        return similarity >= self.similarity_threshold

    def generate_diff(self, old_content: str, new_content: str) -> Dict[str, str]:
        return {
            "old": old_content,
            "new": new_content
        }
