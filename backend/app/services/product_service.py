from sqlalchemy import func, or_, select
from sqlalchemy.orm import Session

from app.models.product import Product
from app.schemas.product import ProductListResponse, ProductRead


class ProductService:
    def __init__(self, db: Session) -> None:
        self.db = db

    def _base_query(self):
        return select(Product).where(Product.is_active.is_(True))

    def list_categories(self) -> list[str]:
        rows = self.db.execute(select(Product.category).where(Product.is_active.is_(True)).distinct()).all()
        return sorted({row[0] for row in rows})

    def get_product(self, product_id: str) -> ProductRead | None:
        product = self.db.get(Product, product_id)
        if not product:
            return None
        return ProductRead.model_validate(product)

    def get_product_model(self, product_id: str) -> Product | None:
        return self.db.get(Product, product_id)

    def search_products(
        self,
        query: str | None = None,
        category: str | None = None,
        min_rating: float | None = None,
        min_price: float | None = None,
        max_price: float | None = None,
        limit: int = 20,
        offset: int = 0,
    ) -> ProductListResponse:
        statement = self._base_query()

        if query:
            lowered = f"%{query.lower()}%"
            statement = statement.where(
                or_(
                    func.lower(Product.name).like(lowered),
                    func.lower(Product.brand).like(lowered),
                    func.lower(Product.category).like(lowered),
                )
            )

        if category and category.lower() not in {"all", "all categories"}:
            statement = statement.where(func.lower(Product.category) == category.lower())

        if min_rating is not None:
            statement = statement.where(Product.rating >= min_rating)

        if min_price is not None:
            statement = statement.where(Product.price >= min_price)

        if max_price is not None:
            statement = statement.where(Product.price <= max_price)

        count_statement = select(func.count()).select_from(statement.subquery())
        total = self.db.execute(count_statement).scalar_one()

        statement = statement.order_by(Product.popularity.desc(), Product.rating.desc(), Product.price.asc())
        statement = statement.offset(offset).limit(limit)

        products = [ProductRead.model_validate(product) for product in self.db.scalars(statement).all()]
        return ProductListResponse(
            products=products,
            total=total,
            limit=limit,
            offset=offset,
            filters={
                "query": query,
                "category": category,
                "min_rating": min_rating,
                "min_price": min_price,
                "max_price": max_price,
            },
        )
