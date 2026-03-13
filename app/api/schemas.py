from pydantic import BaseModel
from typing import List, Optional


class QuestionRequest(BaseModel):
    question: str


class SourceDocument(BaseModel):
    filename: str
    page: Optional[int] = None
    content: str


class QuestionResponse(BaseModel):
    success: bool
    question: str
    answer: str
    sources: List[SourceDocument] = []