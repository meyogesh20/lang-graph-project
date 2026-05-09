from src.graphs.workflow import build_graph
from src.graphs.checkpointer import get_checkpointer


def main():

    with get_checkpointer() as checkpointer:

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
            print("\n========== ANSWER ==========\n")
            print(result["answer"])

            print("\n========== PLAN ==========\n")
            print(result["plan"])

            print("\n========== CRITIQUE ==========\n")
            print(result["critique"])


if __name__ == "__main__":
    main()