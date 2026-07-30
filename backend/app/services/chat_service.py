from datetime import datetime, timezone

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.config import settings
from app.models.chat import ChatMessage, ChatSession
from app.models.product import Product
from app.schemas.chat import ChatRequest, ChatResponse
from app.schemas.product import ProductRead
from app.services.ai_service import AIService


class ChatService:
    def __init__(self, db: Session) -> None:
        self.db = db
        self.ai_service = AIService(mock_enabled=settings.mock_ai_enabled)

    def chat(self, payload: ChatRequest) -> ChatResponse:
        session = self._get_or_create_session(payload.session_id)
        matched_products = self._match_products(payload.message)
        reply, sources, follow_up_questions = self.ai_service.answer_question(payload.message, matched_products)

        self._store_message(session.id, "user", payload.message)
        self._store_message(session.id, "assistant", reply)

        return ChatResponse(
            session_id=session.id,
            reply=reply,
            suggested_products=[ProductRead.model_validate(product) for product in matched_products[:3]],
            sources=sources,
            follow_up_questions=follow_up_questions,
            created_at=datetime.now(timezone.utc),
        )

    def _get_or_create_session(self, session_id: str | None) -> ChatSession:
        if session_id:
            existing = self.db.get(ChatSession, session_id)
            if existing:
                return existing

        session = ChatSession(title="Retail AI Assistant")
        self.db.add(session)
        self.db.commit()
        self.db.refresh(session)
        return session

    def _match_products(self, message: str) -> list[Product]:
        tokens = [token.strip(".,!?$") for token in message.lower().split() if len(token) > 2]
        matched = self.db.scalars(select(Product).where(Product.is_active.is_(True))).all()
        scored = []
        for product in matched:
            score = sum(1 for token in tokens if token in product.name.lower() or token in product.brand.lower() or token in product.category.lower())
            if score:
                scored.append((score, product))

        if not scored:
            scored = [(product.rating, product) for product in matched]

        scored.sort(key=lambda item: (item[0], item[1].rating, item[1].popularity), reverse=True)
        return [product for _, product in scored[:5]]

    def _store_message(self, session_id: str, role: str, content: str) -> None:
        self.db.add(ChatMessage(session_id=session_id, role=role, content=content))
        self.db.commit()
