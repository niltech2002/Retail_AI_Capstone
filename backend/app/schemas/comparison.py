from pydantic import BaseModel

from app.schemas.product import ProductRead


class ComparisonRequest(BaseModel):
    product_1_id: str
    product_2_id: str


class ComparisonFeatureRow(BaseModel):
    feature: str
    product_1_value: str
    product_2_value: str
    winner: str | None = None


class ComparisonResponse(BaseModel):
    product_1: ProductRead
    product_2: ProductRead
    winner: str
    summary: str
    feature_rows: list[ComparisonFeatureRow]
