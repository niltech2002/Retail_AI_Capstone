from datetime import datetime, timezone

from app.models.product import Product


class AIService:
    def __init__(self, mock_enabled: bool = True) -> None:
        self.mock_enabled = mock_enabled

    def summarize_recommendation(self, query: str, products: list[Product]) -> str:
        if not products:
            return f"I could not find strong matches for '{query}', but I can broaden the search."

        top = products[0]
        return (
            f"Based on '{query}', the strongest match is {top.name} from {top.brand}, "
            f"priced at ₹{top.price:,.0f} with a {top.rating:.1f} rating."
        )

    def summarize_comparison(self, product_1: Product, product_2: Product, winner: str) -> str:
        if winner == "tie":
            return (
                f"{product_1.name} and {product_2.name} are closely matched. Choose based on brand preference "
                "or specific feature needs."
            )

        return f"{winner} looks like the better overall choice for most shoppers based on price, rating, and features."

    def answer_question(self, message: str, products: list[Product]) -> tuple[str, list[str], list[str]]:
        lowered = message.lower()
        if not products:
            reply = (
                "I could not find an exact catalog match, but I can still help narrow options by budget, "
                "category, or brand."
            )
        else:
            top = products[0]
            reply = (
                f"For your request '{message}', I would start with {top.name}. "
                f"It has a {top.rating:.1f} rating, costs ₹{top.price:,.0f}, and is currently {top.availability.lower()}."
            )

        sources = [product.name for product in products[:3]]
        follow_ups = [
            "Do you want a budget-friendly alternative?",
            "Should I compare this against similar products?",
            "Do you want only items in stock?",
        ]

        if "compare" in lowered:
            follow_ups.insert(0, "Which two products should I compare?")

        return reply, sources, follow_ups

    def generated_at(self) -> datetime:
        return datetime.now(timezone.utc)
