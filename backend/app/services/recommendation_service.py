import logging

from sqlalchemy.orm import Session

from app.core.config import settings
from app.models.product import Product
from app.schemas.recommendation import RecommendationItem, RecommendationRequest, RecommendationResponse
from app.services.ai_service import AIService
from app.services.langgraph_agent import LangGraphRetailAgent
from app.services.product_service import ProductService
from app.services.rag_service import RAGService


logger = logging.getLogger(__name__)


class RecommendationService:
    def __init__(self, db: Session) -> None:
        self.db = db
        self.product_service = ProductService(db)
        self.ai_service = AIService(mock_enabled=settings.mock_ai_enabled)
        self.agent = LangGraphRetailAgent(db)
        self.rag_service = RAGService(db)

    def recommend(self, payload: RecommendationRequest) -> RecommendationResponse:
        catalog = self.product_service.search_products(
            query=payload.query,
            category=payload.category,
            min_rating=payload.min_rating,
            min_price=payload.min_price,
            max_price=payload.max_price,
            limit=50,
        ).products

        if not catalog:
            catalog = self._fallback_catalog_from_rag(payload)

        ranked = sorted(
            catalog,
            key=lambda product: (
                self._score_product(product, payload.query),
                product.rating,
                product.popularity,
            ),
            reverse=True,
        )[: payload.limit]

        recommendations = [
            RecommendationItem(
                product=product,
                score=self._score_product(product, payload.query),
                reason=self._reason_for_product(product, payload.query),
                matched_attributes=self._matched_attributes(product, payload.query),
            )
            for product in ranked
        ]

        actual_products = [self.product_service.get_product_model(item.product.id) for item in recommendations]
        products_for_summary = [product for product in actual_products if product is not None]

        # Trigger tool-calling accessory recommendations via agent
        accessories = self.agent._tool_recommend_accessories(products_for_summary)
        summary = self.ai_service.summarize_recommendation(payload.query, products_for_summary, accessories)

        logger.info(
            "recommendation_completed query=%s recommendation_ids=%s accessory_names=%s",
            payload.query,
            [item.product.id for item in recommendations],
            [item.get("name") for item in accessories],
        )

        return RecommendationResponse(
            query=payload.query,
            summary=summary,
            applied_filters={
                "category": payload.category,
                "min_rating": payload.min_rating,
                "min_price": payload.min_price,
                "max_price": payload.max_price,
                "limit": payload.limit,
            },
            recommendations=recommendations,
        )

    def _fallback_catalog_from_rag(self, payload: RecommendationRequest) -> list[Product]:
        retrieved_docs = self.rag_service.retrieve(payload.query, limit=10)
        fallback: list[Product] = []
        seen_ids: set[str] = set()

        for item in retrieved_docs:
            if item.product_id in seen_ids:
                continue
            product = self.product_service.get_product_model(item.product_id)
            if product is None:
                continue

            if payload.category and product.category.lower() != payload.category.lower():
                continue
            if payload.min_rating is not None and product.rating < payload.min_rating:
                continue
            if payload.min_price is not None and product.price < payload.min_price:
                continue
            if payload.max_price is not None and product.price > payload.max_price:
                continue

            seen_ids.add(item.product_id)
            fallback.append(product)

        return fallback

    def _score_product(self, product: Product, query: str) -> float:
        score = product.rating * 20 + product.popularity * 0.5
        lowered = query.lower()
        if lowered and lowered in product.name.lower():
            score += 20
        if lowered and lowered in product.brand.lower():
            score += 10
        if any(token in lowered for token in ["budget", "cheap", "affordable"]) and product.price < 30000:
            score += 8
        if any(token in lowered for token in ["gaming", "performance"]) and any("gaming" in tag for tag in product.tags):
            score += 12
        return score

    def _reason_for_product(self, product: Product, query: str) -> str:
        lowered = query.lower()
        reasons = []
        if lowered in product.name.lower() or lowered in product.brand.lower():
            reasons.append("direct keyword match")
        if product.rating >= 4.5:
            reasons.append("high user rating")
        if product.price < 50000:
            reasons.append("fits requested budget")
        if not reasons:
            reasons.append("strong catalog relevance")
        return ", ".join(reasons)

    def _matched_attributes(self, product: Product, query: str) -> list[str]:
        lowered = query.lower()
        matches: list[str] = []
        if lowered in product.name.lower():
            matches.append("name")
        if lowered in product.brand.lower():
            matches.append("brand")
        if lowered in product.category.lower():
            matches.append("category")
        if any(token in lowered for token in product.tags):
            matches.append("tag")
        return matches or ["catalog_similarity"]
