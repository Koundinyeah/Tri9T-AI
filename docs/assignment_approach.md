# Assignment Approach Document

This document outlines the engineering approach, methodology, and architectural decisions made to fulfill the requirements of the AI Engineering Internship Assignment.

## 1. System Architecture & Methodology

We adopted **Clean Architecture** to ensure the system is maintainable, highly cohesive, and loosely coupled. By separating the codebase into distinct layers (`api`, `services`, `repositories`, `models`, `schemas`, and `parser`), the business logic remains entirely agnostic to the delivery mechanism (FastAPI) and the database (SQLAlchemy). 

### Why Clean Architecture?
- **Testability**: Core services can be tested without needing a running server or live database.
- **Scalability**: If the project pivots from SQLite to PostgreSQL or MongoDB, only the database configuration and repository layer need to change.
- **Maintainability**: New team members can easily locate logic based on clear domain boundaries.

## 2. OCR and Document Parsing Strategy

Parsing complex documents like the "CT-200 manual" requires robust handling of unstructured PDF data. We utilized a **Hybrid Parsing Strategy**:
- **PyMuPDF (fitz)**: Chosen for its speed and ability to extract precise font characteristics (size, weight). This is critical for heuristically distinguishing a `Heading` from a `Paragraph`.
- **pdfplumber**: Specifically integrated to handle table extraction, which PyMuPDF struggles with natively.
- **PyTesseract**: Included as a fallback OCR engine in case the uploaded PDF is a flat, scanned image rather than a digitally native document.

## 3. Hierarchical Tree Reconstruction

Documents are inherently hierarchical, but PDFs are structurally flat. Our approach to tree reconstruction leverages a **Stack-Based State Machine**:
1. Every node is assigned a semantic "level" (e.g., `Heading 1` is level 1, `Paragraphs` inherit their parent's level).
2. As we iterate sequentially through the document, we push headings onto a stack.
3. If a new heading has a *higher* or *equal* level to the top of the stack, we pop the stack until we find the correct parent.
4. Non-heading nodes (paragraphs, lists, tables) are automatically appended as children to the heading currently sitting at the top of the stack.

## 4. Versioning and Staleness Detection

Detecting changes across versions is complex because minor typos should not break a node's identity, but significant alterations must be flagged.
- **Deterministic Hashing**: We normalize all text (stripping excess whitespace, standardizing unicode) and compute a SHA-256 hash. If hashes match exactly, the node is `fresh`.
- **Fuzzy Semantic Matching**: If the hash fails, we fall back to `RapidFuzz` (using `token_sort_ratio`). If the similarity score is above 85%, we classify the node as `modified`. If no match is found, the node is considered `deleted`.

## 5. LLM Integration

The requirement to generate QA pairs using an LLM introduces the risk of unstructured, unpredictable outputs.
- We integrated **Google Gemini (`gemini-pro`)** due to its large context window and strong reasoning capabilities.
- **Prompt Engineering**: The prompt strictly enforces a JSON schema and explicitly forbids markdown wrappers.
- **Resilience**: The service includes an automatic retry loop that catches `JSONDecodeError` and re-attempts the generation up to 3 times before gracefully failing and alerting the user via FastAPI `HTTPException`.

## 6. Testing and Quality Assurance

A backend system is only as good as its tests. We implemented a `pytest` suite targeting the most complex, error-prone algorithms:
- **Hashing Logic**: Ensuring text normalization behaves consistently.
- **Hierarchy Builder**: Verifying that deeply nested sub-headings and paragraphs route to the correct parent nodes.
- **API Health**: Ensuring the dependency injection and routing work seamlessly.

## Conclusion

This backend system was built to simulate a production-ready application at a rapidly moving startup. It prioritizes data integrity, robust parsing heuristics, resilient LLM integrations, and maintainable software architecture.
