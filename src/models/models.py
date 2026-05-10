from langchain_openai import ChatOpenAI
from langchain_openai import OpenAIEmbeddings

# LLM initialization
def initialize_llm(model="gpt-4.1-nano", temperature=0):
    openai_llm = ChatOpenAI(
        model=model,
        temperature=temperature
    )
    
    response = openai_llm.invoke("Hello, how are you?")

    return f"Response: {response.content}"

def chat_model(model="gpt-4.1-nano"):
    openai_llm = ChatOpenAI(
        model=model,
        temperature=0,
        streaming=True
    )
    print(f"Initialized chat model: {model}")
    return openai_llm

## Embedding model initialization
def embedding_model(model="text-embedding-3-small"):

    embedding_model = OpenAIEmbeddings(
        model=model
    )
    
    return embedding_model


if __name__ == "__main__":
    print(initialize_llm())