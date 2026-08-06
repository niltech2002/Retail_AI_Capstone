from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.insights import InsightsResponse
from app.services.insight_service import InsightService

router = APIRouter()


@router.get("", response_model=InsightsResponse)
def get_insights(
    category: str | None = None,
    product_id: str | None = None,
    db: Session = Depends(get_db),
) -> InsightsResponse:
    return InsightService(db).generate(category=category, product_id=product_id)
