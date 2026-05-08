from langchain_openai import ChatOpenAI

def initialize_llm(model="gpt-4.1-nano"):
    openai_llm = ChatOpenAI(
        model=model,
    )
    
    response = openai_llm.invoke("Hello, how are you?")

    return f"Response: {response.content}"

if __name__ == "__main__":
    print(initialize_llm())