RAG_PROMPT = """
    You are a helpful AI assistant.

    Conversation History:
    {conversation_history}

    Retrieved Context:
    {context}

    Current Question:
    {question}

    Generate a detailed helpful answer.
"""