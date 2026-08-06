from datetime import datetime, timezone
import logging

from sqlalchemy.orm import Session

from app.models.chat import ChatMessage, ChatSession
from app.schemas.chat import ChatRequest, ChatResponse
from app.schemas.product import ProductRead
from app.services.langgraph_agent import LangGraphRetailAgent


logger = logging.getLogger(__name__)


class ChatService:
    def __init__(self, db: Session) -> None:
        self.db = db
        self.agent = LangGraphRetailAgent(db)

    def chat(self, payload: ChatRequest) -> ChatResponse:
        session = self._get_or_create_session(payload.session_id)
        
        # Execute LangGraph State Machine agent workflow
        agent_state = self.agent.execute(payload.message)

        reply = agent_state.get("reply", "I'm sorry, I couldn't process your request.")
        sources = agent_state.get("sources", [])
        follow_ups = agent_state.get("follow_ups", [])
        products_dict = agent_state.get("products", [])

        # Convert products_dict to ProductRead models if available
        suggested_products = []
        for p in products_dict[:3]:
            try:
                suggested_products.append(ProductRead.model_validate(p))
            except Exception:
                pass

        self._store_message(session.id, "user", payload.message)
        self._store_message(session.id, "assistant", reply)

        logger.info(
            "chat_completed session_id=%s source_count=%s source_ids=%s suggested_products=%s",
            session.id,
            len(sources),
            sources,
            [product.id for product in suggested_products],
        )

        return ChatResponse(
            session_id=session.id,
            reply=reply,
            suggested_products=suggested_products,
            sources=sources,
            follow_up_questions=follow_ups,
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

    def _store_message(self, session_id: str, role: str, content: str) -> None:
        self.db.add(ChatMessage(session_id=session_id, role=role, content=content))
        self.db.commit()
