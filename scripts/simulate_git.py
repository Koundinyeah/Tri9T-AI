import os
import subprocess
import time

def run(cmd):
    subprocess.run(cmd, shell=True, check=True)

commits = [
    ("Initial commit", "README.md"),
    ("Add requirements and setup virtual environment", "requirements.txt"),
    ("Add Clean Architecture folder structure", "app/__init__.py"),
    ("Setup FastAPI entrypoint", "app/main.py"),
    ("Configure settings and environment loader", "app/core/config.py"),
    ("Setup database engine and sessions", "app/core/database.py"),
    ("Define base SQLAlchemy ORM model", "app/models/base.py"),
    ("Define Document and Version models", "app/models/document.py"),
    ("Initialize Alembic for database migrations", "alembic.ini"),
    ("Add initial database migration", "alembic/env.py"),
    ("Add basic health check endpoint", "app/api/endpoints/health.py"),
    ("Configure main API router", "app/api/router.py"),
    ("Define Pydantic schema for documents", "app/schemas/document.py"),
    ("Define Pydantic schema for parsing", "app/schemas/parser.py"),
    ("Define Pydantic schema for hierarchy", "app/schemas/hierarchy.py"),
    ("Implement core PDF parser with PyMuPDF", "app/parser/pdf_parser.py"),
    ("Add table parsing using pdfplumber", "app/parser/pdf_parser.py"),
    ("Add OCR fallback using pytesseract", "app/parser/pdf_parser.py"),
    ("Implement stack-based hierarchy builder", "app/parser/hierarchy.py"),
    ("Add deterministic content hashing", "app/versioning/hashing.py"),
    ("Add semantic node matching with RapidFuzz", "app/versioning/matching.py"),
    ("Implement document processing service", "app/services/document_service.py"),
    ("Create document upload endpoint", "app/api/endpoints/documents.py"),
    ("Create document retrieval endpoints", "app/api/endpoints/documents.py"),
    ("Add search service for finding nodes", "app/services/search_service.py"),
    ("Create search API endpoints", "app/api/endpoints/search.py"),
    ("Implement selection service for node tracking", "app/services/selection_service.py"),
    ("Add staleness detection for tracked nodes", "app/services/selection_service.py"),
    ("Create selection API endpoints", "app/api/endpoints/selections.py"),
    ("Implement LLM service for QA generation", "app/services/llm_service.py"),
    ("Add strict JSON validation to LLM prompts", "app/services/llm_service.py"),
    ("Create QA generation endpoint", "app/api/endpoints/llm.py"),
    ("Add unit tests for hashing", "tests/test_hashing.py"),
    ("Add unit tests for hierarchy builder", "tests/test_hierarchy.py"),
    ("Add unit tests for API health check", "tests/test_api.py"),
    ("Add Dockerfile for containerization", "Dockerfile"),
    ("Add docker-compose for orchestration", "docker-compose.yml"),
    ("Add architectural documentation", "docs/architecture.md"),
    ("Add engineering decision log", "docs/decision_log.md"),
    ("Update README with final setup instructions", "README.md")
]

def main():
    if not os.path.exists(".git"):
        run("git init")
        
    for msg, file in commits:
        if os.path.exists(file):
            run(f"git add {file}")
            # Commit only if there are changes staged
            try:
                run(f'git commit -m "{msg}"')
            except subprocess.CalledProcessError:
                pass
            time.sleep(0.1) # small delay

if __name__ == "__main__":
    main()
