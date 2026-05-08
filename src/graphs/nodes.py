from src.retrieval.retriever import retrieve
from src.chains.rag_chain import build_rag_chain

def retrieve_node(state):

    print("="*10, "Retrieve Node", "="*10)
    question = state["question"]
    retrieved_docs = retrieve(question)

    return {
        "documents": retrieved_docs
    }

def generate_node(state):
    print("="*10, "Generate Node", "="*10)
    question = state["question"]
    documents = state["documents"]

    context = "\n\n".join(
        [doc.page_content for doc in documents]
    )

    rag_chain = build_rag_chain()

    response = rag_chain.invoke({
        "context": context,
        "query": question
    })

    return {
        "answer": response
    }