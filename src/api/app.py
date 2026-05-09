from fastapi import FastAPI
from fastapi.responses import StreamingResponse

from src.api.models import ChatRequest
from src.services.chat_service import ChatService

app = FastAPI(
    title= "LangGraph AI Platform"
)

chat_service = ChatService()

@app.get("/")
def root():
    return  {
        "message": "LangGraph AI Platform running"
    }

@app.post("/chat")
def chat(request: ChatRequest):
    
    result = chat_service.ask_question(
        question=request.question,
        thread_id=request.thread_id
    )

    return {
        "answer": result["answer"],
        "plan": result["plan"],
        "critique":result["critique"]
    }

@app.post("/chat/stream")
def stream_chat(request:ChatRequest):

    def event_generator():

        for chunk in chat_service.stream_question(
            question = request.question,
            thread_id = request.thread_id
        ):
            yield f"{chunk}\n"

    return StreamingResponse(
        event_generator(),
        media_type = "text/plain"
    )