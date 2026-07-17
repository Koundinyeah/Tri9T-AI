from sqlalchemy.orm import Session
from app.models.document import Document, DocumentVersion, Node
from app.parser.pdf_parser import PDFParser
from app.parser.hierarchy import HierarchyBuilder
from app.versioning.hashing import compute_content_hash
from app.schemas.hierarchy import HierarchicalNode

class DocumentService:
    def __init__(self, db: Session):
        self.db = db

    def process_document(self, file_path: str, filename: str, title: str = None) -> Document:
        # Check if doc exists
        doc = self.db.query(Document).filter(Document.filename == filename).first()
        is_new = False
        if not doc:
            doc = Document(filename=filename, title=title)
            self.db.add(doc)
            self.db.commit()
            self.db.refresh(doc)
            is_new = True

        version_number = 1
        if not is_new:
            latest_version = self.db.query(DocumentVersion).filter(DocumentVersion.document_id == doc.id).order_by(DocumentVersion.version_number.desc()).first()
            version_number = latest_version.version_number + 1

        new_version = DocumentVersion(document_id=doc.id, version_number=version_number)
        self.db.add(new_version)
        self.db.commit()
        self.db.refresh(new_version)

        # Parse and build hierarchy
        parser = PDFParser(file_path)
        parsed_nodes = parser.parse()
        builder = HierarchyBuilder()
        forest = builder.build(parsed_nodes)

        # Save nodes
        self._save_forest(forest, new_version.id)
        
        return doc

    def _save_forest(self, forest: list[HierarchicalNode], version_id: int, parent_db_id: int = None):
        for h_node in forest:
            db_node = Node(
                version_id=version_id,
                parent_id=parent_db_id,
                node_type=h_node.node_type,
                level=h_node.level,
                content=h_node.content,
                content_hash=compute_content_hash(h_node.content),
                order_index=h_node.order_index
            )
            self.db.add(db_node)
            self.db.commit()
            self.db.refresh(db_node)
            
            if h_node.children:
                self._save_forest(h_node.children, version_id, db_node.id)

    def get_document(self, document_id: int) -> Document:
        return self.db.query(Document).filter(Document.id == document_id).first()

    def get_documents(self, limit: int = 100, offset: int = 0) -> list[Document]:
        return self.db.query(Document).limit(limit).offset(offset).all()

    def get_version_tree(self, version_id: int):
        nodes = self.db.query(Node).filter(Node.version_id == version_id).order_by(Node.order_index).all()
        
        node_map = {n.id: {"id": n.id, "node_type": n.node_type, "content": n.content, "children": []} for n in nodes}
        roots = []
        for n in nodes:
            if n.parent_id:
                node_map[n.parent_id]["children"].append(node_map[n.id])
            else:
                roots.append(node_map[n.id])
        return roots
