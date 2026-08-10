from fastapi import APIRouter, Depends
from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.comparison import ComparisonRequest, ComparisonResponse
from app.services.comparison_service import ComparisonService

router = APIRouter()


@router.post("", response_model=ComparisonResponse)
def compare_products(
    payload: ComparisonRequest,
    db: Session = Depends(get_db),
) -> ComparisonResponse:
    try:
        return ComparisonService(db).compare(payload)
    except ValueError as error:
        raise HTTPException(status_code=404, detail=str(error)) from error
