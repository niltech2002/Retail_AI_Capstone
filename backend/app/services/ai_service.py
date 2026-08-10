from datetime import datetime, timezone

from app.models.product import Product
from app.services.llm_service import LLMService


class AIService:
    def __init__(self, mock_enabled: bool = True) -> None:
        self.mock_enabled = mock_enabled
        self.llm_service = LLMService()

    def summarize_recommendation(self, query: str, products: list[Product], accessories: list[dict] | None = None) -> str:
        products_dict = [
            {
                "name": p.name,
                "brand": p.brand,
                "price": p.price,
                "rating": p.rating,
            }
            for p in products
        ]
        return self.llm_service.generate_recommendation_summary(query, products_dict, accessories or [])

    def summarize_comparison(self, product_1: Product, product_2: Product, winner: str) -> str:
        p1_dict = {"name": product_1.name, "brand": product_1.brand, "price": product_1.price, "rating": product_1.rating}
        p2_dict = {"name": product_2.name, "brand": product_2.brand, "price": product_2.price, "rating": product_2.rating}
        return self.llm_service.generate_comparison_summary(p1_dict, p2_dict, winner, [])

    def answer_question(self, message: str, products: list[Product]) -> tuple[str, list[str], list[str]]:
        products_dict = [
            {
                "name": p.name,
                "brand": p.brand,
                "price": p.price,
                "rating": p.rating,
            }
            for p in products
        ]
        context = {"intent": "product_info", "products": products_dict}
        return self.llm_service.generate_chat_response(message, context)

    def generated_at(self) -> datetime:
        return datetime.now(timezone.utc)
