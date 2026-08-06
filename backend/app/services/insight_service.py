from datetime import datetime, timezone

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.synthetic_data import load_customer_interactions
from app.models.product import Product
from app.schemas.insights import KPI, InsightsResponse, SeriesPoint
from app.services.llm_service import LLMService


class InsightService:
    def __init__(self, db: Session) -> None:
        self.db = db
        self.llm_service = LLMService()

    def generate(self, category: str | None = None, product_id: str | None = None) -> InsightsResponse:
        products = self.db.scalars(select(Product).where(Product.is_active.is_(True))).all()
        interactions = self._filter_interactions(load_customer_interactions(), category, product_id)
        filtered_products = self._filter_products(products, category, product_id)
        total_products = len(filtered_products)
        avg_rating = (sum(product.rating for product in filtered_products) / total_products) if total_products else 0.0
        total_customers = len({item.get("customer_id") for item in interactions})
        total_orders = len(interactions)
        revenue = sum(float(item.get("order_value", 0)) for item in interactions)

        category_totals: dict[str, float] = {}
        monthly_buckets: dict[str, float] = {}
        positive_topics: dict[str, int] = {}
        complaint_topics: dict[str, int] = {}
        customer_segments_map: dict[str, int] = {}
        product_lookup = {product.id: product for product in products}

        for interaction in interactions:
            item_category = interaction.get("category", "Unknown")
            category_totals[item_category] = category_totals.get(item_category, 0) + float(interaction.get("order_value", 0))
            month = interaction.get("month", "Unknown")
            monthly_buckets[month] = monthly_buckets.get(month, 0) + float(interaction.get("order_value", 0))

            segment = interaction.get("customer_segment", "Unknown")
            customer_segments_map[segment] = customer_segments_map.get(segment, 0) + 1

            if interaction.get("sentiment") == "positive":
                topic = interaction.get("topic", "Positive experience")
                positive_topics[topic] = positive_topics.get(topic, 0) + 1
            elif interaction.get("sentiment") == "negative":
                topic = interaction.get("topic", "Customer complaint")
                complaint_topics[topic] = complaint_topics.get(topic, 0) + 1

        monthly_sales = [
            SeriesPoint(label=month, value=value)
            for month, value in sorted(monthly_buckets.items())
        ]

        category_performance = [
            SeriesPoint(label=category_name, value=round(total / 1000, 2))
            for category, total in sorted(category_totals.items(), key=lambda item: item[1], reverse=True)
            for category_name in [category]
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
            for product in sorted(filtered_products, key=lambda item: (item.rating, item.popularity), reverse=True)[:5]
        ]

        customer_segments = [
            {"segment": segment, "share": round((count / total_orders) * 100, 1) if total_orders else 0}
            for segment, count in sorted(customer_segments_map.items(), key=lambda item: item[1], reverse=True)
        ]

        top_positives = [item[0] for item in sorted(positive_topics.items(), key=lambda item: item[1], reverse=True)[:3]]
        top_complaints = [item[0] for item in sorted(complaint_topics.items(), key=lambda item: item[1], reverse=True)[:3]]
        summary = self.llm_service.generate_insights_summary(
            {
                "interactions": total_orders,
                "customers": total_customers,
                "avg_rating": round(avg_rating, 2),
                "revenue": revenue,
            },
            top_complaints,
            top_positives,
        )

        source_names = []
        for interaction in interactions[:5]:
            product = product_lookup.get(interaction.get("product_id"))
            if product is not None:
                source_names.append(f"interaction:{interaction.get('interaction_id')}:{product.name}")

        return InsightsResponse(
            generated_at=datetime.now(timezone.utc),
            summary=summary,
            overview=[
                KPI(label="Products", value=f"{total_products}+"),
                KPI(label="Customers", value=f"{total_customers}"),
                KPI(label="Orders", value=f"{total_orders}"),
                KPI(label="Avg Rating", value=f"{avg_rating:.1f}"),
                KPI(label="Revenue", value=f"₹{revenue:,.0f}"),
            ],
            monthly_sales=monthly_sales,
            category_performance=category_performance,
            top_products=top_products,
            customer_segments=customer_segments,
            filters={"category": category, "product_id": product_id},
            sources=source_names,
        )

    def _filter_products(
        self,
        products: list[Product],
        category: str | None,
        product_id: str | None,
    ) -> list[Product]:
        filtered = products
        if category:
            filtered = [product for product in filtered if product.category.lower() == category.lower()]
        if product_id:
            filtered = [product for product in filtered if product.id == product_id]
        return filtered or products

    def _filter_interactions(
        self,
        interactions: list[dict[str, object]],
        category: str | None,
        product_id: str | None,
    ) -> list[dict[str, object]]:
        filtered = interactions
        if category:
            filtered = [item for item in filtered if str(item.get("category", "")).lower() == category.lower()]
        if product_id:
            filtered = [item for item in filtered if item.get("product_id") == product_id]
        return filtered or interactions
