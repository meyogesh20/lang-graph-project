from langgraph.graph import (StateGraph, START, END)
from src.graphs.state import GraphState
from src.graphs.nodes import (
    retrieve_node,
    generate_node,
    grade_documents_node,
    web_search_node,
    planner_node,
    critique_node,
    merge_documents_node
    )

def build_graph(checkpointer):
    workflow = StateGraph(GraphState)
    
    # Add custom nodes
    workflow.add_node("planner", planner_node)
    workflow.add_node("retrieve", retrieve_node)
    workflow.add_node("grade_documents", grade_documents_node)
    workflow.add_node("web_search", web_search_node)    
    workflow.add_node("generate", generate_node)
    workflow.add_node("critique", critique_node)
    workflow.add_node("merge_document",merge_documents_node)

    # Define transitions / Edges
    workflow.add_edge(START, "planner")
    workflow.add_edge("planner", "retrieve")
    workflow.add_edge("planner", "web_search")
    workflow.add_edge("retrieve", "merge_document")
    workflow.add_edge("web_search", "merge_document")

    workflow.add_edge("merge_document", "generate")

    workflow.add_edge("generate", "critique")
    workflow.add_edge("critique", END)

    # Compile the graph with the provided checkpointer
    graph = workflow.compile(
        checkpointer=checkpointer
    )

    return graph