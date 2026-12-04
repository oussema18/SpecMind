
from fastapi import FastAPI

from rag import answer_question
from .schemas import AskRequest, AskResponse


app = FastAPI(
    title="SpecMind API",
    description="RAG system for logistics product datasheets",
    version="1.0.0"
)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/ask", response_model=AskResponse)
def ask(request: AskRequest):

    result = answer_question(
        query=request.query,
        top_k=request.top_k
    )

    return result
