from langchain_core.documents import Document
from langchain_core.messages import (HumanMessage, AIMessage)
from src.tools.web_search import search_tool
from src.retrieval.retriever import retrieve
from src.models.models import chat_model
from src.prompts.agent_prompts import (PLANNER_AGENT_PROMPT,CRITIQUE_AGENT_PROMPT)
from src.prompts.rag_prompt import RAG_PROMPT
from src.schemas.planner_schema import PlannerResponse
from src.schemas.critique_schema import CritiqueResponse


def retrieve_node(state):

    question = state["question"]
    retrieved_docs = retrieve(question)

    return {
        "documents": retrieved_docs
    }

def generate_node(state):

    question = state["question"]
    documents = state["documents"]
    messages = state.get("messages", [])  
    # Retrieve relevant documents and prepare context
    context = "\n\n".join(
        [doc.page_content for doc in documents]
    )
    # Prepare conversation history for the prompt
    conversation_history = "\n".join([
        f"{msg.type}: {msg.content}"
        for msg in messages
    ])

    prompt = RAG_PROMPT.format(
        question=question,
        context=context,
        conversation_history=conversation_history
    )
    llm = chat_model()
    response = llm.invoke(prompt)

    answer = response.content

    updated_messages = messages + [
        HumanMessage(content=question),
        AIMessage(content=answer)
    ]

    return {
        "answer": answer,
        "messages": updated_messages,
        "documents": documents
    }

def grade_documents_node(state):

    docs = state["documents"]

    valid_docs = [
        doc for doc in docs if doc.page_content.strip()
    ]
    # Simple grading logic based on document length (for demonstration purposes)
    score = len(valid_docs)

    print(f"Grading documents based on count: {score}")

    return {
        "documents": valid_docs,
        "retrieval_score": score
    }

def route_question(state):

    score = state.get("retrieval_score", 0)

    print(f"Routing decision based on retrieval score: {score}")
    if score > 3:
        print("Routing to Generate Node")
        return "generate"
    
    print("ROUTE: Web Search")
    return "web_search"

# add planner agent
def planner_node(state):

    question = state["question"]

    messages = state.get("messages", [])

    structure_llm = chat_model().with_structured_output(
        PlannerResponse
    )
    conversation_history = "\n".join([
        f"{msg.type}: {msg.content}"
        for msg in messages
    ])


    prompt = PLANNER_AGENT_PROMPT.format(
        question=question,
        conversation_history=conversation_history
    )

    response = structure_llm.invoke(prompt)

    return {
        "plan": response.model_dump()
    }

# add critique agent
def critique_node(state):

    answer = state["answer"]

    structured_llm = chat_model().with_structured_output(
        CritiqueResponse
    )
    prompt = CRITIQUE_AGENT_PROMPT.format(
        answer=answer
    )
    response = structured_llm.invoke(prompt)

    return {
        "critique": response.model_dump()
    }

def web_search_node(state):

    question = state["question"]

    results = search_tool.invoke(question)

    docs = []

    for result in results[:5]:
        if isinstance(result, dict):
            content = f"""
            Title: {result.get('title', 'No Title')}
            Snippet: {result.get('snippet', 'No Snippet')}
            """

            docs.append(Document(
                page_content=content,
            ))

    return {
        "web_documents": docs
    }


def merge_documents_node(state):

    retrieved_docs = state.get("documents",[])

    web_docs = state.get("web_documents",[])

    combined_docs = retrieved_docs + web_docs

    return {
        "documents": combined_docs
    }
