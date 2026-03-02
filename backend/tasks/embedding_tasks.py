from backend.services.rag_pipeline import generate_embeddings

def embed_chunks(doc_id: str, chunks: list):
    """Generate vector embeddings for data chunks"""
    print(f"Generating embeddings for {len(chunks)} chunks of document {doc_id}...")
    generate_embeddings(doc_id, chunks)
    
    # Store in vector DB
    return True
