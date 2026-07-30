from datetime import datetime

from pydantic import BaseModel


class KPI(BaseModel):
    label: str
    value: str
    delta: str | None = None


class SeriesPoint(BaseModel):
    label: str
    value: float


class InsightsResponse(BaseModel):
    generated_at: datetime
    overview: list[KPI]
    monthly_sales: list[SeriesPoint]
    category_performance: list[SeriesPoint]
    top_products: list[dict[str, object]]
    customer_segments: list[dict[str, object]]
