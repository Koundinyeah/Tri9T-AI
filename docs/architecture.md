# Architecture Document

## High-Level Design
The system uses **Clean Architecture** to ensure testability, maintainability, and scalability. It decouples the core domain logic from the delivery mechanism (FastAPI) and storage (SQLAlchemy + SQLite).

## Components
1. **API Layer (`app/api`)**: FastAPI endpoints that route HTTP requests, perform initial schema validation via Pydantic, and call the appropriate service.
2. **Service Layer (`app/services`)**: Business logic orchestrators. They handle interactions between the database, external LLM APIs, and the parsing engine.
3. **Domain & Data Access (`app/models` & `app/schemas`)**: Defines database tables (SQLAlchemy) and DTOs (Pydantic).
4. **Parsing Engine (`app/parser`)**: The core algorithm using PyMuPDF and pdfplumber to extract and classify document nodes.
5. **Versioning Engine (`app/versioning`)**: Deterministic hashing and RapidFuzz semantic matching to detect changes across document updates.

## Database Schema (ER Summary)
- `Document`: High-level representation of a PDF file.
- `DocumentVersion`: A specific uploaded version of a Document.
- `Node`: A single parsed element (heading, paragraph, list, table) linked to a `DocumentVersion`. Can have a `parent_id` pointing to another Node.
- `Selection` & `SelectionNode`: Represents a user-curated list of nodes across various documents for impact analysis.
