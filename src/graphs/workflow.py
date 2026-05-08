from langgraph.graph import StateGraph, START, END
from src.graphs.state import GraphState
from src.graphs.nodes import retrieve_node, generate_node

def build_graph():
    workflow = StateGraph(GraphState)
    
    # Add custome nodes
    workflow.add_node("retrieve", retrieve_node)
    workflow.add_node("generate", generate_node)

    # Define transitions
    workflow.add_edge(START, "retrieve")
    workflow.add_edge("retrieve", "generate")
    workflow.add_edge("generate", END)

    graph = workflow.compile()

    return graph