import pytest
from app.parser.hierarchy import HierarchyBuilder
from app.schemas.parser import ParsedNode

def test_hierarchy_builder():
    nodes = [
        ParsedNode(node_type="heading", content="H1", level=1, order_index=0),
        ParsedNode(node_type="paragraph", content="P1", order_index=1),
        ParsedNode(node_type="heading", content="H2", level=2, order_index=2),
        ParsedNode(node_type="paragraph", content="P2", order_index=3),
        ParsedNode(node_type="heading", content="H1b", level=1, order_index=4),
        ParsedNode(node_type="paragraph", content="P3", order_index=5),
    ]
    
    builder = HierarchyBuilder()
    forest = builder.build(nodes)
    
    assert len(forest) == 2
    
    # Check H1
    h1 = forest[0]
    assert h1.content == "H1"
    assert len(h1.children) == 2 # P1 and H2
    assert h1.children[0].content == "P1"
    assert h1.children[1].content == "H2"
    
    # Check H2's children
    h2 = h1.children[1]
    assert len(h2.children) == 1
    assert h2.children[0].content == "P2"
    
    # Check H1b
    h1b = forest[1]
    assert h1b.content == "H1b"
    assert len(h1b.children) == 1
    assert h1b.children[0].content == "P3"
