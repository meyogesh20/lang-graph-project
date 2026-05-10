from src.graphs.checkpointer import get_checkpointer
from src.graphs.workflow import build_graph


class ChatService:

    def __init__(self):

        self.checkpointer = get_checkpointer()
        self.graph = build_graph(
            self.checkpointer
        )

        self.sessions = {}

    def ask_question(
        self,
        question,
        thread_id="default-user"
    ):

        messages = self.sessions.get(
            thread_id,
            []
        )

        config = {
            "configurable": {
                "thread_id": thread_id
            }
        }

        result = self.graph.invoke(
            {
                "question": question,
                "messages": messages
            },
            config=config
        )

        self.sessions[thread_id] = result.get(
            "messages",
            messages,
        )

        documents = result.get("documents", [])

        sources = []

        for doc in documents:

            source = doc.metadata.get("source", "Unknown")

            sources.append(source)

        return {
            "answer": result["answer"],
            "plan": result.get("plan"),
            "critique": result.get("critique"),
            "sources": list(set(sources)),
            "documents": [
                {
                    "content": doc.page_content,
                    "source": doc.metadata.get("source", "Unknown")
                }
                for doc in documents
            ]
        }

    def stream_question(
        self,
        question,
        thread_id="default-user"
    ):

        messages = self.sessions.get(
            thread_id,
            []
        )

        config = {
            "configurable": {
                "thread_id": thread_id
            }
        }

        for chunk in self.graph.stream(
            {
                "question": question,
                "messages": messages
            },
            config=config
        ):

            yield chunk