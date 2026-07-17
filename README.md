# AI Engineering Internship Backend

A robust backend system for document parsing, hierarchical tree reconstruction, versioning, and LLM QA generation.

## Architecture

This project strictly follows Clean Architecture principles:
- **`app/api/`**: REST API endpoints (FastAPI)
- **`app/core/`**: Configuration and database setup
- **`app/models/`**: SQLAlchemy ORM models
- **`app/schemas/`**: Pydantic validation schemas
- **`app/services/`**: Core business logic
- **`app/parser/`**: PyMuPDF and pdfplumber based PDF OCR parsing and hierarchical reconstruction
- **`app/versioning/`**: Deterministic content hashing and RapidFuzz based fuzzy matching
- **`app/llm/`**: Integration with Google Gemini for structured QA generation

## Setup

1. **Create Virtual Environment & Install Dependencies**:
   ```bash
   python -m venv venv
   .\venv\Scripts\activate
   pip install -r requirements.txt
   ```

2. **Database Migrations**:
   The system uses SQLite by default. Run Alembic to apply migrations:
   ```bash
   alembic upgrade head
   ```

3. **Environment Variables**:
   Create a `.env` file in the root directory and add your LLM API Key:
   ```env
   LLM_API_KEY=your_gemini_api_key_here
   ```

4. **Run the Server**:
   ```bash
   uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
   ```
   Access the API documentation at `http://localhost:8000/api/v1/openapi.json`.

## Core Features

- **Robust OCR**: Extracts headings, paragraphs, lists, and tables.
- **Tree Persistence**: Rebuilds the hierarchical tree based on heading levels and font sizes.
- **Versioning & Staleness**: Matches nodes across versions using SHA-256 hashes and fuzzy logic.
- **LLM QA**: Generates strict JSON structured Q&A pairs from document nodes with automatic retries.
