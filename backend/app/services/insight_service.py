from datetime import datetime, timezone

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.product import Product
from app.schemas.insights import KPI, InsightsResponse, SeriesPoint


class InsightService:
    def __init__(self, db: Session) -> None:
        self.db = db

    def generate(self) -> InsightsResponse:
        products = self.db.scalars(select(Product).where(Product.is_active.is_(True))).all()
        total_products = len(products)
        avg_rating = (sum(product.rating for product in products) / total_products) if total_products else 0.0
        total_customers = total_products * 1450
        total_orders = total_products * 320
        revenue = sum(product.price for product in products) * 4.2

        category_totals: dict[str, float] = {}
        for product in products:
            category_totals[product.category] = category_totals.get(product.category, 0) + product.price * max(product.popularity, 1)

        monthly_sales = [
            SeriesPoint(label=month, value=value)
            for month, value in zip(
                ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
                [120, 160, 180, 140, 220, 260],
            )
        ]

        category_performance = [
            SeriesPoint(label=category, value=round(total / 100000, 2))
            for category, total in sorted(category_totals.items(), key=lambda item: item[1], reverse=True)
        ]

        top_products = [
            {
                "id": product.id,
                "name": product.name,
                "category": product.category,
                "rating": product.rating,
                "price": product.price,
                "popularity": product.popularity,
            }
            for product in sorted(products, key=lambda item: (item.rating, item.popularity), reverse=True)[:5]
        ]

        customer_segments = [
            {"segment": "New Visitors", "share": 32},
            {"segment": "Returning Buyers", "share": 41},
            {"segment": "Power Shoppers", "share": 27},
        ]

        return InsightsResponse(
            generated_at=datetime.now(timezone.utc),
            overview=[
                KPI(label="Products", value=f"{total_products}+"),
                KPI(label="Customers", value=f"{int(total_customers / 1000)}K+"),
                KPI(label="Orders", value=f"{int(total_orders / 1000)}K+"),
                KPI(label="Avg Rating", value=f"{avg_rating:.1f}"),
                KPI(label="Revenue", value=f"₹{revenue:,.0f}"),
            ],
            monthly_sales=monthly_sales,
            category_performance=category_performance,
            top_products=top_products,
            customer_segments=customer_segments,
        )
