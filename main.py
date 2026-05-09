from src.graphs.workflow import build_graph
from src.graphs.checkpointer import get_checkpointer


def main():

    checkpointer = get_checkpointer()
    graph = build_graph(checkpointer)

    config = {
        "configurable": {
            "thread_id": "user-1"
        }
    }
    messages = []
    while True:

        question = input("\nAsk Question: ")

        if question.lower() == "exit":
            break

        result = graph.invoke(
            {
                "question": question,
                "messages": messages
            },
            config=config
        )
        messages = result.get("messages", [])
        print("\n========== ANSWER ==========")
        print(result["answer"])

        print("\n========== PLAN ==========")
        print(result["plan"])

        print("\n========== CRITIQUE ==========")
        print(result["critique"])


if __name__ == "__main__":
    main()