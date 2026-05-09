from typing import TypedDict, List
from langchain_core.documents import Document
from langchain_core.messages import BaseMessage

class GraphState(TypedDict):

    documents: List[Document]
    web_document: List[Document]
    message: List[BaseMessage]
    question: str
    answer: str
    retrieval_score: float
    plan: dict
    critique: dict
    


  