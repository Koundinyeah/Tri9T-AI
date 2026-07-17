from fastapi import APIRouter
from app.api.endpoints import health, documents, search, selections, llm

api_router = APIRouter()
api_router.include_router(health.router, prefix="/health", tags=["health"])
api_router.include_router(documents.router, prefix="/documents", tags=["documents"])
api_router.include_router(search.router, prefix="/search", tags=["search"])
api_router.include_router(selections.router, prefix="/selections", tags=["selections"])
api_router.include_router(llm.router, prefix="/llm", tags=["llm"])
