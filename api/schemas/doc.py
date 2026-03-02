from pydantic import BaseModel
from typing import Optional, Dict, Any, List

class DocumentCreate(BaseModel):
    title: str
    content: str
    metadata: Optional[Dict[str, Any]] = None

class DocumentResponse(BaseModel):
    id: str
    title: str
    status: str
    metadata: Optional[Dict[str, Any]] = None

class SearchQuery(BaseModel):
    query: str
    filters: Optional[Dict[str, Any]] = None
    top_k: int = 5

class SearchResult(BaseModel):
    id: str
    title: str
    score: float
    snippet: str
