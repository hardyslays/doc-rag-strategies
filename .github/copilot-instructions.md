# Document RAG strategies playground App

* This system is a two components application designed to implement and experiment with Retrieval-Augmented Generation (RAG) strategies for document processing. 
* The first component is a FastAPI-based backend that provides endpoints for document management and retrieval, and stage the documents for indexing, embedding and knowledge base generation. 
* The second component is a Python batch processing script that listens to new document processing requests in the job queue (which FastAPI backend will populate) and performs the necessary steps to process the documents, including indexing, embedding generation, and knowledge base creation.
* The FastAPI application will serve as the user requests interface, allowing users to perform activities including document ingestion, document search, document retrieval, document status, and query execution on the knowledgebase using different mechanisms.
* The batch processing script will listen the job queue for new document ingestion and processing requrests, and process the document asynchronously using the strategies provided in the metadata db. The batch processing script will also update the document status in the database as it progresses through the different stages of processing, allowing users to track the status of their documents in real-time.


## Details of the 'api' sub-component:
* It is a FastAPI application that provides endpoints for document management and retrieval, and stage the documents for indexing, embedding and knowledge base generation.
* It will provide following endpoints:
 * POST /documents: To ingest a new document into the system. The request body will include the document content, metadata, and the RAG strategy to be used for processing the document. The response will be the document ID and the initial status of the document processing.
 * GET /documents: To list all the processed documents (by their ID) in the system along with their status and metadata.
 * GET /documents/{document_id}: To retrieve the specific document by its ID.
 * GET /documents/{document_id}/status: To retrieve the status and metadata of a specific document by its ID.
 * Get /query: To execute a query on the knowledgebase across all documents. The request body will include the query and the retrieval mechanism to be used. The response will be the retrieved information from the knowledgebase based on the query and retrieval mechanism specified.
 * GET /query/{document_id}: To execute a query on the knowledgebase for a specific document. The request body will include the query and the retrieval mechanism to be used. The response will be the retrieved information from the knowledgebase based on the query and retrieval mechanism specified.
 * GET /health: To check the health status of the API. The response will indicate whether the API is healthy and operational.

## Details of the 'batch processing' sub-component:
* It is a Python script that listens to new document processing requests in the job queue (which FastAPI backend will populate) and performs the necessary steps to process the documents, including indexing, embedding generation, and knowledge base creation.
* The batch processing script will perform the following steps for each document processing request:
 * Listen to the job queue for new document processing requests.
 * For each new request, retrieve the document content, metadata, and RAG strategy from the database.
 * Process the document according to the specified RAG strategy, which may include:
  * Indexing: Create an index of the document content for efficient retrieval.
  * Enrichment: Enrich the document content with additional information (e.g., metadata, external data sources) to enhance the retrieval process.
  * Embedding Generation: Generate embeddings for the document content using a pre-trained model.
  * Knowledge Base Creation: Create a knowledge base from the document content and store it in a vector database (e.g., Chroma DB).
 * Update the document status in the database and the job queue as it progresses through the different stages of processing (e.g., "processing", "completed", "failed").
 * Handle any errors that may occur during processing and update the document status accordingly.

## Tech stack used:
* FastAPI: For building the backend API.
* Pydantic: For data validation and serialization.
* Uvicorn: For running the FastAPI application.
* SQLite: For storing document metadata and processing status (for simplicity, but can be replaced with any other database).
* redis queue: For managing the job queue for document processing.
* Chroma Db: For vector storage and retrieval.
* Langchain: For implementing RAG strategies.
* Gemini API: For LLM interactions.
* Note that we can use several embedding generation models, so that should be a modular plug and play implementation as well. We can start with OpenAI embedding models and then add more as needed.
* The system will be designed to be modular and extensible, allowing for easy addition of new RAG strategies, retrieval mechanisms, and embedding generation models as needed. 


## Additional information for code generation:
* The code should follow the overall structure of the project, and ensure that no breaking changes are introduced to the existing codebase.
* The code should be modular and extensible, allowing for easy addition of new features and functionalities
* The code should include appropriate error handling and validation to ensure robustness and reliability of the system.
* The code should include comments and documentation to explain the functionality and usage of different components and functions.
* The code should be designed to be easily testable, with clear separation of concerns and modular components that can be independently tested.
* The code should be free of any security vulnerabilities, and should follow best practices for secure coding and data handling.