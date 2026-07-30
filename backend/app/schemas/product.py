from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class ProductRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    name: str
    category: str
    brand: str
    price: float
    rating: float
    review_count: int
    availability: str
    image_url: str
    description: str
    features: list[str]
    tags: list[str]
    popularity: int
    is_active: bool
    created_at: datetime
    updated_at: datetime


class ProductListResponse(BaseModel):
    products: list[ProductRead]
    total: int
    limit: int
    offset: int
    filters: dict[str, object] = Field(default_factory=dict)
