def enrich_metadata(doc_id: str, metadata: dict):
    """Run NLP models or LLMs to extract entities, summaries, or metadata tags"""
    print(f"Enriching document {doc_id}...")
    
    # E.g., Use an LLM to generate summary
    enriched_data = {
        "summary": "This is a summary of the document automatically generated",
        "entities": ["entity1", "entity2"]
    }
    
    # Update DB with enriched data
    return enriched_data
