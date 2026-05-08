from langchain_community.vectorstores import FAISS
from src.models.models import embedding_model

# Vectorstore creation
def create_vectorstore(chuns):
    embeddings = embedding_model()

    vectorstore = FAISS.from_documents(
        chuns,
        embeddings
    )

    vectorstore.save_local("vectorstore")

    return vectorstore