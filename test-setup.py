from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()

def verify():
    llm = ChatOpenAI(model="gpt-4o") # or gpt-4o-mini for cost efficiency
    response = llm.invoke("Hello, are you online?")
    print(f"Response: {response.content}")

if __name__ == "__main__":
    verify()