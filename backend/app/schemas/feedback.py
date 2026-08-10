from datetime import datetime
from pydantic import BaseModel, Field


class FeedbackCreateRequest(BaseModel):
    workflow: str = Field(description="chat, recommendation, comparison, or insights")
    helpful: bool
    query: str
    session_id: str | None = None
    comment: str | None = None


class FeedbackCreateResponse(BaseModel):
    status: str
    created_at: datetime


class FeedbackSummaryResponse(BaseModel):
    total: int
    helpful: int
    unhelpful: int