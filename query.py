from fastapi import APIRouter
from pydantic import BaseModel

from app.services.rag_chain import rag_answer

router = APIRouter()


class QueryRequest(BaseModel):
    question: str


@router.post("/")
def query_rag(request: QueryRequest):
    response = rag_answer(request.question)
    return response

