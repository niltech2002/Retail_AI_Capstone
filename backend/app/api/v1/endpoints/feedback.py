from fastapi import APIRouter

from app.schemas.feedback import FeedbackCreateRequest, FeedbackCreateResponse, FeedbackSummaryResponse
from app.services.feedback_service import FeedbackService

router = APIRouter()


@router.post("", response_model=FeedbackCreateResponse)
def capture_feedback(payload: FeedbackCreateRequest) -> FeedbackCreateResponse:
    return FeedbackService().create(payload)


@router.get("/summary", response_model=FeedbackSummaryResponse)
def feedback_summary() -> FeedbackSummaryResponse:
    return FeedbackService().summary()