# Decision Log

| Date | Decision | Rationale | Alternatives Considered |
|---|---|---|---|
| **2026-07-17** | **Use PyMuPDF + pdfplumber for parsing** | PyMuPDF excels at font-size extraction (crucial for heuristic heading detection), while pdfplumber excels at table extraction. A hybrid approach ensures maximum accuracy for manuals like CT-200. | pdfminer.six (slower), PyPDF2 (poor text formatting). |
| **2026-07-17** | **Use Stack-based Hierarchy Reconstruction** | Documents follow a linear flow where headings encapsulate subsequent paragraphs until a heading of equal or greater prominence appears. A stack perfectly models this. | Recursive regex parsing (too brittle). |
| **2026-07-17** | **Use RapidFuzz for Semantic Node Matching** | Exact content hashing fails if a single typo is fixed. RapidFuzz allows semantic similarity matching (e.g. 85% threshold) to track a node's evolution across versions. | LLM-based matching (too slow/expensive). |
| **2026-07-17** | **SQLite Default Database** | Ensures easy local setup and testing for the assignment evaluation. The SQLAlchemy ORM ensures it can be swapped to PostgreSQL by just changing the `DATABASE_URL`. | PostgreSQL (requires extra setup for reviewers). |
| **2026-07-17** | **Google Gemini for LLM QA** | Provides robust structured JSON outputs via prompt engineering and is highly cost-effective for large contexts. | OpenRouter/OpenAI (viable alternatives, requires different keys). |
