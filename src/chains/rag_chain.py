from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

from src.retrieval.retriever import retrieve
from src.models.models import chat_model
from src.prompts.rag_prompt import RAG_PROMPT

def build_rag_chain():
    # Step 1: Initialize the LLM
    llm = chat_model()

    # Step 2: Create a prompt template
    prompt = PromptTemplate(
        template=RAG_PROMPT,
        input_variables=["conversation_history", "context", "query"]
    )

    chain = prompt | llm | StrOutputParser()

    return chain

def ask_question(query):

    # Step 1: Retrieve relevant documents
    retrieved_docs = retrieve(query)

    # Step 2:Join the retrieved documents into a single context string
    context = "\n\n".join(
        [doc.page_content for doc in retrieved_docs]
    )
    
    # Step 3: Run the chain with the retrieved documents and the query
    rag_chain = build_rag_chain()

    # Step 4: Invoke the chain with the context and query
    response = rag_chain.invoke({
        "context": context,
        "question": query
    })

    # Step 5: Extract sources from the retrieved documents
    sources = [
        doc.metadata.get("source", "Unknown") for doc in retrieved_docs
    ]

    return {
        "answer": response,
        "sources": sources
    }

if __name__ == "__main__":

    while True:
        question = input("Enter your question: ")

        if question.lower() in ["exit", "quit"]:
            print("Exiting the RAG system. Goodbye!")
            break
        
        answer = ask_question(question)
        print("Answer:")
        print(answer)