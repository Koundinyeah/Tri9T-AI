from typing import List
from app.schemas.parser import ParsedNode
from app.schemas.hierarchy import HierarchicalNode
import hashlib

class HierarchyBuilder:
    def build(self, parsed_nodes: List[ParsedNode]) -> List[HierarchicalNode]:
        forest = []
        stack = []

        for p_node in parsed_nodes:
            h_id = self._generate_id(p_node)
            h_node = HierarchicalNode(
                id=h_id,
                node_type=p_node.node_type,
                content=p_node.content,
                level=p_node.level,
                order_index=p_node.order_index,
                metadata=p_node.metadata,
                children=[]
            )

            if h_node.node_type == "heading":
                current_level = h_node.level or 1
                
                while stack and stack[-1][1] >= current_level:
                    stack.pop()
                    
                if stack:
                    parent_node = stack[-1][0]
                    parent_node.children.append(h_node)
                else:
                    forest.append(h_node)
                    
                stack.append((h_node, current_level))
            else:
                if stack:
                    parent_node = stack[-1][0]
                    parent_node.children.append(h_node)
                else:
                    forest.append(h_node)

        return forest

    def _generate_id(self, node: ParsedNode) -> str:
        hash_input = f"{node.order_index}_{node.node_type}_{node.content}".encode('utf-8')
        return hashlib.sha256(hash_input).hexdigest()[:16]
