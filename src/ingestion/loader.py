from langchain_community.document_loaders import TextLoader
from pathlib import Path

DATA_PATH = "data/raw"

def load_documents():
    docs = []

    for file in Path(DATA_PATH).glob("*.txt"):
        loader = TextLoader(str(file))
        docs.extend(loader.load())

    return docs

if __name__ == "__main__":
    documents = load_documents()
    print(documents)

                                     