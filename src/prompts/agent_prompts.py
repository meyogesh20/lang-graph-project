
PLANNER_AGENT_PROMPT = """
    You are a planning agent.

    Decide the best strategy to answer this question
    Conversation History:
    {conversation_history}

    Question: 
    {question}

    Determine the best strategy to answer the question.

    Consider:
    - Prior conversation context
    - Whether retrieval is enough to answer the question
    - Whether web search may help

    Return:
    1. Concise execution plan
    2. Suggested strategy
    """

CRITIQUE_AGENT_PROMPT = """
    You are a critique agent.

    Evaluate this answer for:
     - Correctness
     - Clarity
     - Completeness

     Answer: {answer}

    Return a concise feedback.
    """