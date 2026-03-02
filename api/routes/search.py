from fastapi import APIRouter, Depends
from typing import List
from api.schemas.doc import SearchQuery, SearchResult

router = APIRouter()

@router.post("/", response_model=List[SearchResult])
async def search_documents(query: SearchQuery):
    # Connect to vector store repo to perform searches
    pass
