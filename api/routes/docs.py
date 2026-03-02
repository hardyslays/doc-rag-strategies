from fastapi import APIRouter, Depends, BackgroundTasks
from api.schemas.doc import DocumentCreate, DocumentResponse
from api.services.doc_service import process_document

router = APIRouter()

@router.post("/", response_model=DocumentResponse)
async def upload_document(doc: DocumentCreate, background_tasks: BackgroundTasks):
    result = await process_document(doc, background_tasks)
    return result

@router.get("/{doc_id}", response_model=DocumentResponse)
async def get_document(doc_id: str):
    # Retrieve document from repo
    pass
