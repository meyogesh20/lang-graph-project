from langchain_community.vectorstores import FAISS
from src.models.models import embedding_model

def retrieve(query): 
    embeddings = embedding_model()
    vectorstore = FAISS.load_local(
        "vectorstore",
        embeddings,
        allow_dangerous_deserialization=True
    )
    
    retriever = vectorstore.as_retriever(
        search_kwargs={"k": 5}
    )

    relevant_docs = retriever.invoke(query)

    # Temporarily print retrieved documents for debugging
    # print(f"Retrieved {len(relevant_docs)} documents for query: '{query}'") 
    
    # for doc in relevant_docs:

    #     print(f"Document content: {doc.page_content}...")  
    #     print("="*50)  # Separator for readability

    return relevant_docs

if __name__ == "__main__":
    result = retrieve(
        "What is LangChain?"
    )
    print(f"Metadata of the retrieved documents: {[doc.metadata for doc in result]}")
    for doc in result:
        
        print(doc.page_content)