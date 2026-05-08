from src.graphs.workflow import build_graph

def main():
    graph = build_graph()

    for event in graph.stream({
        "question": "What is LangGraph?"
    }):
        print(event)

if __name__ == "__main__":
    main()
