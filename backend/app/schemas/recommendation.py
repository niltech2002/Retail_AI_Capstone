from pydantic import BaseModel, Field

from app.schemas.product import ProductRead


class RecommendationRequest(BaseModel):
    query: str
    category: str | None = None
    min_rating: float | None = Field(default=None, ge=0, le=5)
    min_price: float | None = Field(default=None, ge=0)
    max_price: float | None = Field(default=None, ge=0)
    limit: int = Field(default=3, ge=1, le=20)


class RecommendationItem(BaseModel):
    product: ProductRead
    score: float
    reason: str
    matched_attributes: list[str]


class RecommendationResponse(BaseModel):
    query: str
    summary: str
    applied_filters: dict[str, object]
    recommendations: list[RecommendationItem]
