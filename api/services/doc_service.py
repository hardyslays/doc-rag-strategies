import uuid
from typing import Dict, Any
from fastapi import BackgroundTasks
from api.schemas.doc import DocumentCreate, DocumentResponse
from backend.core.queue import enqueue_task

async def process_document(doc: DocumentCreate, background_tasks: BackgroundTasks) -> DocumentResponse:
    doc_id = str(uuid.uuid4())
    
    # Save raw document to DB via repo here...
    
    # Enqueue pipeline task
    # Using celery/RQ enqueueing
    enqueue_task("backend.tasks.ingestion.ingest_document", str(doc_id), doc.content, doc.metadata or {})
    
    return DocumentResponse(
        id=doc_id,
        title=doc.title,
        status="processing",
        metadata=doc.metadata
    )
