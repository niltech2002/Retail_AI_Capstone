from datetime import datetime

from pydantic import BaseModel, Field

from app.schemas.product import ProductRead


class ChatRequest(BaseModel):
    session_id: str | None = None
    message: str = Field(min_length=1, max_length=1000)
    history: list[dict[str, str]] = Field(default_factory=list)


class ChatResponse(BaseModel):
    session_id: str
    reply: str
    suggested_products: list[ProductRead]
    sources: list[str]
    follow_up_questions: list[str]
    created_at: datetime
