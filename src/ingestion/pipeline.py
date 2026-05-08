from src.ingestion.chunker import split_documents
from src.ingestion.loader import load_documents
from src.retrieval.vectorstore import create_vectorstore

def run_pipeline():
    # Step 1: Load documents
    documents = load_documents()

    # Step 2: Split documents into chunks
    chunks = split_documents(documents)

    # Step 3: Create vectorstore from chunks
    create_vectorstore(chunks)

    print(f"Pipeline completed successfully. Processed {len(documents)} documents into {len(chunks)} chunks and stored in vectorstore.")


if __name__ == "__main__":
    run_pipeline()