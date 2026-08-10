import logging

from sqlalchemy.orm import Session

from app.core.config import settings
from app.models.product import Product
from app.schemas.comparison import ComparisonFeatureRow, ComparisonRequest, ComparisonResponse
from app.schemas.product import ProductRead
from app.services.ai_service import AIService
from app.services.langgraph_agent import LangGraphRetailAgent


logger = logging.getLogger(__name__)


class ComparisonService:
    def __init__(self, db: Session) -> None:
        self.db = db
        self.ai_service = AIService(mock_enabled=settings.mock_ai_enabled)
        self.agent = LangGraphRetailAgent(db)

    def compare(self, payload: ComparisonRequest) -> ComparisonResponse:
        product_1 = self._resolve_product(payload.product_1_id)
        product_2 = self._resolve_product(payload.product_2_id)

        feature_rows = self._feature_rows(product_1, product_2)
        winner = self._winner(product_1, product_2)

        # Delegate comparison evaluation to LangGraph LLM service
        summary = self.ai_service.summarize_comparison(product_1, product_2, winner)

        logger.info(
            "comparison_completed product_1=%s product_2=%s winner=%s",
            product_1.id,
            product_2.id,
            winner,
        )

        return ComparisonResponse(
            product_1=ProductRead.model_validate(product_1),
            product_2=ProductRead.model_validate(product_2),
            winner=winner,
            summary=summary,
            feature_rows=feature_rows,
        )

    def _resolve_product(self, product_id: str) -> Product:
        product = self.db.get(Product, product_id)
        if not product:
            raise ValueError(f"Product '{product_id}' not found")
        return product

    def _winner(self, product_1: Product, product_2: Product) -> str:
        score_1 = product_1.rating * 100 + product_1.popularity - (product_1.price / 1000)
        score_2 = product_2.rating * 100 + product_2.popularity - (product_2.price / 1000)
        if abs(score_1 - score_2) < 5:
            return "tie"
        return product_1.name if score_1 > score_2 else product_2.name

    def _feature_rows(self, product_1: Product, product_2: Product) -> list[ComparisonFeatureRow]:
        return [
            ComparisonFeatureRow(
                feature="Price",
                product_1_value=f"₹{product_1.price:,.0f}",
                product_2_value=f"₹{product_2.price:,.0f}",
                winner=product_1.name if product_1.price < product_2.price else product_2.name,
            ),
            ComparisonFeatureRow(
                feature="Rating",
                product_1_value=f"{product_1.rating:.1f} ⭐",
                product_2_value=f"{product_2.rating:.1f} ⭐",
                winner=product_1.name if product_1.rating > product_2.rating else product_2.name,
            ),
            ComparisonFeatureRow(
                feature="Brand",
                product_1_value=product_1.brand,
                product_2_value=product_2.brand,
                winner=None,
            ),
            ComparisonFeatureRow(
                feature="Category",
                product_1_value=product_1.category,
                product_2_value=product_2.category,
                winner=None,
            ),
            ComparisonFeatureRow(
                feature="Availability",
                product_1_value=product_1.availability,
                product_2_value=product_2.availability,
                winner=product_1.name if product_1.availability == "In Stock" and product_2.availability != "In Stock" else product_2.name,
            ),
        ]
