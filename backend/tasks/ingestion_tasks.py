from backend.core.queue import enqueue_task

def ingest_document(doc_id: str, content: str, metadata: dict):
    """
    Main entrypoint for processing a loaded document.
    Chunk the file, then enqueue the chunks for embedding and enrichment.
    """
    print(f"Ingesting document {doc_id}...")
    
    # Chunking logic
    chunks = [{"text": content[i:i+1000]} for i in range(0, len(content), 1000)]
    
    # Enqueue embedding task
    enqueue_task("backend.tasks.embedding.embed_chunks", doc_id, chunks)
    
    # Enqueue enrichment task
    enqueue_task("backend.tasks.enrichment.enrich_metadata", doc_id, metadata)
    
    return True
