from fastapi import APIRouter
from api.routes import docs, search

router = APIRouter()
router.include_router(docs.router, prefix="/docs", tags=["documents"])
router.include_router(search.router, prefix="/search", tags=["search"])
