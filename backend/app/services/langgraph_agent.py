import logging
import re
from typing import Any, Callable, TypedDict
from sqlalchemy.orm import Session
from sqlalchemy import select

from app.models.product import Product
from app.core.synthetic_data import load_customer_interactions
from app.services.llm_service import LLMService
from app.services.rag_service import RAGService

logger = logging.getLogger(__name__)


class AgentState(TypedDict):
    message: str
    intent: str
    products: list[dict[str, Any]]
    retrieval_context: list[dict[str, Any]]
    accessories: list[dict[str, Any]]
    recommendations: list[dict[str, Any]]
    comparison_data: dict[str, Any] | None
    insights_data: dict[str, Any] | None
    tool_calls: list[dict[str, Any]]
    reply: str
    sources: list[str]
    follow_ups: list[str]


class LangGraphRetailAgent:
    """LangGraph-orchestrated retail assistant agent.
    
    Supports state machine execution with graph node routing,
    tool calling (rule-based accessory bundles & catalog filtering),
    AI product comparison, and customer review insights.
    """

    def __init__(self, db: Session) -> None:
        self.db = db
        self.llm_service = LLMService()
        self.rag_service = RAGService(db)
        self._graph = self._build_graph()

    def _build_graph(self) -> Any:
        """Build and compile LangGraph StateGraph if available, or fallback to graph execution runner."""
        try:
            from langgraph.graph import StateGraph, END

            workflow = StateGraph(AgentState)

            # Add graph nodes
            workflow.add_node("intent_router", self._node_intent_router)
            workflow.add_node("recommendation_tools", self._node_recommendation_tools)
            workflow.add_node("comparison_tools", self._node_comparison_tools)
            workflow.add_node("insights_tools", self._node_insights_tools)
            workflow.add_node("general_tools", self._node_general_tools)
            workflow.add_node("llm_response", self._node_llm_response)

            # Set entry point
            workflow.set_entry_point("intent_router")

            # Conditional routing based on state['intent']
            def route_intent(state: AgentState) -> str:
                intent = state.get("intent", "general")
                if intent == "recommendation":
                    return "recommendation_tools"
                elif intent == "comparison":
                    return "comparison_tools"
                elif intent == "insights":
                    return "insights_tools"
                return "general_tools"

            workflow.add_conditional_edges(
                "intent_router",
                route_intent,
                {
                    "recommendation_tools": "recommendation_tools",
                    "comparison_tools": "comparison_tools",
                    "insights_tools": "insights_tools",
                    "general_tools": "general_tools",
                },
            )

            # All tool nodes flow to llm_response
            workflow.add_edge("recommendation_tools", "llm_response")
            workflow.add_edge("comparison_tools", "llm_response")
            workflow.add_edge("insights_tools", "llm_response")
            workflow.add_edge("general_tools", "llm_response")

            workflow.add_edge("llm_response", END)

            return workflow.compile()
        except ImportError:
            logger.info("langgraph package not present in current runtime. Using state machine graph runner.")
            return None

    def execute(self, message: str) -> AgentState:
        """Execute state graph for a user query."""
        initial_state: AgentState = {
            "message": message,
            "intent": "general",
            "products": [],
            "retrieval_context": [],
            "accessories": [],
            "recommendations": [],
            "comparison_data": None,
            "insights_data": None,
            "tool_calls": [],
            "reply": "",
            "sources": [],
            "follow_ups": [],
        }

        if self._graph is not None:
            try:
                final_state = self._graph.invoke(initial_state)
                return final_state
            except Exception as e:
                logger.error(f"LangGraph execution error: {e}. Running manual graph pipeline.")

        # Fallback graph state execution
        state = self._node_intent_router(initial_state)
        intent = state["intent"]
        if intent == "recommendation":
            state = self._node_recommendation_tools(state)
        elif intent == "comparison":
            state = self._node_comparison_tools(state)
        elif intent == "insights":
            state = self._node_insights_tools(state)
        else:
            state = self._node_general_tools(state)

        state = self._node_llm_response(state)
        return state

    # ==================== Graph Nodes ====================

    def _node_intent_router(self, state: AgentState) -> AgentState:
        intent = self.llm_service.classify_intent(state["message"])
        state["intent"] = intent
        return state

    def _node_recommendation_tools(self, state: AgentState) -> AgentState:
        query = state["message"]
        retrieved = self.rag_service.retrieve(query)
        matched = self._products_from_retrieval(retrieved)
        accessories = self._tool_recommend_accessories(matched)

        state["products"] = [self._product_to_dict(p) for p in matched[:3]]
        state["retrieval_context"] = [self._retrieved_document_to_dict(doc) for doc in retrieved]
        state["accessories"] = accessories
        state["tool_calls"].append({
            "tool": "rag_retrieve_and_recommend_accessories",
            "input": query,
            "retrieved_count": len(retrieved),
            "output_count": len(accessories),
        })
        return state

    def _node_comparison_tools(self, state: AgentState) -> AgentState:
        query = state["message"]
        retrieved = self.rag_service.retrieve(query)
        matched = self._products_from_retrieval(retrieved)
        state["retrieval_context"] = [self._retrieved_document_to_dict(doc) for doc in retrieved]

        if len(matched) < 2:
            state["comparison_data"] = None
            state["products"] = [self._product_to_dict(p) for p in matched[:2]]
            state["tool_calls"].append(
                {
                    "tool": "compare_products",
                    "status": "insufficient_matches",
                    "matched_count": len(matched),
                }
            )
            return state

        p1, p2 = matched[0], matched[1]

        p1_dict = self._product_to_dict(p1)
        p2_dict = self._product_to_dict(p2)

        winner = p1.name if (p1.rating * 100 + p1.popularity) >= (p2.rating * 100 + p2.popularity) else p2.name

        comp_data = {
            "product_1": p1_dict,
            "product_2": p2_dict,
            "winner": winner,
            "feature_rows": [
                {"feature": "Price", "p1": f"₹{p1.price:,.0f}", "p2": f"₹{p2.price:,.0f}", "winner": p1.name if p1.price < p2.price else p2.name},
                {"feature": "Rating", "p1": f"{p1.rating:.1f}⭐", "p2": f"{p2.rating:.1f}⭐", "winner": p1.name if p1.rating > p2.rating else p2.name},
                {"feature": "Brand", "p1": p1.brand, "p2": p2.brand, "winner": None},
                {"feature": "Availability", "p1": p1.availability, "p2": p2.availability, "winner": p1.name if p1.availability == "In Stock" else p2.name},
            ],
        }
        state["comparison_data"] = comp_data
        state["products"] = [p1_dict, p2_dict]
        state["tool_calls"].append({"tool": "compare_products", "p1": p1.id, "p2": p2.id})
        return state

    def _node_insights_tools(self, state: AgentState) -> AgentState:
        interactions = load_customer_interactions()
        total_reviews = len(interactions)
        ratings = [float(item.get("rating", 0)) for item in interactions if item.get("rating") is not None]
        avg_rating = (sum(ratings) / len(ratings)) if ratings else 0.0
        positive = sum(1 for item in interactions if str(item.get("sentiment", "")).lower() == "positive")
        satisfaction = (positive / total_reviews * 100) if total_reviews else 0.0

        topic_counts: dict[str, int] = {}
        for item in interactions:
            topic = str(item.get("topic", "General"))
            topic_counts[topic] = topic_counts.get(topic, 0) + 1

        top_topics = [name for name, _count in sorted(topic_counts.items(), key=lambda x: x[1], reverse=True)[:3]]

        state["insights_data"] = {
            "overview": [
                {"label": "Total Reviews", "value": f"{total_reviews:,}"},
                {"label": "Average Rating", "value": f"{avg_rating:.1f} / 5.0"},
                {"label": "Customer Satisfaction", "value": f"{satisfaction:.0f}%"},
            ],
            "top_positives": top_topics or ["Great value", "Good quality", "Fast delivery"],
            "top_complaints": top_topics or ["Limited stock", "Late delivery"],
        }
        state["tool_calls"].append({"tool": "fetch_customer_insights", "status": "success"})
        return state

    def _node_general_tools(self, state: AgentState) -> AgentState:
        retrieved = self.rag_service.retrieve(state["message"])
        matched = self._products_from_retrieval(retrieved)
        state["products"] = [self._product_to_dict(p) for p in matched[:3]]
        state["retrieval_context"] = [self._retrieved_document_to_dict(doc) for doc in retrieved]
        state["tool_calls"].append({
            "tool": "rag_retrieve",
            "input": state["message"],
            "retrieved_count": len(retrieved),
        })
        return state

    def _node_llm_response(self, state: AgentState) -> AgentState:
        intent = state["intent"]

        if self._is_out_of_scope(state):
            state["reply"] = (
                "I can help only with retail shopping in this assistant. "
                "Please ask about products, prices, comparisons, recommendations, availability, or customer insights."
            )
            state["sources"] = ["Retail Catalog"]
            state["follow_ups"] = [
                "Tell me your budget and category.",
                "Ask me to compare two products.",
                "Ask for top-rated options in a category.",
            ]
            state["products"] = []
            return state

        if intent == "comparison" and state.get("comparison_data"):
            cd = state["comparison_data"]
            summary = self.llm_service.generate_comparison_summary(
                cd["product_1"], cd["product_2"], cd["winner"], cd["feature_rows"]
            )
            state["reply"] = f"**Product Comparison:**\n{summary}"
            state["sources"] = [cd["product_1"]["name"], cd["product_2"]["name"]]
            state["follow_ups"] = ["Which feature matters most to you?", "Do you want to see accessories for either item?"]
        elif intent == "recommendation":
            if not state.get("products"):
                state["reply"] = (
                    "I could not find matching products in the current dataset for that request. "
                    "Please ask using product names, categories, budget, or features available in this catalog."
                )
                state["sources"] = ["Retail Catalog"]
                state["follow_ups"] = [
                    "Show top-rated phones under 30000.",
                    "Recommend laptops under 80000.",
                    "Suggest products in Home & Kitchen.",
                ]
                return state
            summary = self.llm_service.generate_recommendation_summary(
                state["message"], state["products"], state["accessories"]
            )
            state["reply"] = summary
            state["sources"] = [item["source"] for item in state.get("retrieval_context", [])[:3]]
            state["follow_ups"] = ["Would you like to compare these products?", "Do you want to set a custom budget limit?"]
        elif intent == "comparison":
            state["reply"] = (
                "I need at least two matching products from the dataset to compare. "
                "Please provide two product names available in the catalog."
            )
            state["sources"] = ["Retail Catalog"]
            state["follow_ups"] = [
                "Compare iPhone 15 and Nova Budget Smartphone.",
                "Compare Apex Gaming Laptop and ZenLite Ultrabook Pro 14.",
            ]
        elif intent == "insights" and state.get("insights_data"):
            ins = state["insights_data"]
            summary = self.llm_service.generate_insights_summary(
                ins["overview"], ins["top_complaints"], ins["top_positives"]
            )
            state["reply"] = summary
            state["sources"] = ["Customer Reviews Analysis"]
            state["follow_ups"] = ["Would you like to analyze a specific product category?", "Do you want to view quarterly trend reports?"]
        else:
            reply, sources, follow_ups = self.llm_service.generate_chat_response(state["message"], state)
            state["reply"] = reply
            state["sources"] = sources
            state["follow_ups"] = follow_ups

        if not state["sources"]:
            state["sources"] = [p["name"] for p in state["products"][:3]]

        return state

    def _is_out_of_scope(self, state: AgentState) -> bool:
        """Detect non-retail prompts and avoid answering outside product-assistant scope."""
        message = (state.get("message") or "").strip().lower()
        if not message:
            return False

        # If we have concrete product evidence, treat query as in-scope.
        if state.get("products"):
            return False
        if any((item.get("score") or 0) >= 0.2 for item in state.get("retrieval_context", [])):
            return False

        retail_keywords = {
            "buy", "shopping", "shop", "store", "product", "products", "catalog", "price", "budget",
            "discount", "offer", "deal", "rating", "review", "compare", "comparison", "recommend",
            "recommendation", "spec", "specs", "feature", "features", "availability", "stock",
            "brand", "warranty", "delivery", "return", "refund", "customer", "insight", "insights",
            "electronics", "fashion", "beauty", "sports", "kitchen", "laptop", "phone", "mobile",
            "headphones", "watch", "shoes", "camera", "tablet", "tv", "appliance",
        }
        tokens = set(re.findall(r"[a-z0-9]+", message))
        keyword_hit = bool(tokens & retail_keywords)

        intent = state.get("intent", "general")
        if keyword_hit:
            return False

        return intent in {"general", "product_info", "recommendation", "comparison", "insights"}

    # ==================== Helpers & Tools ====================

    def _search_catalog(self, query: str) -> list[Product]:
        tokens = [t.strip(".,!?$").lower() for t in query.split() if len(t) > 2]
        all_products = self.db.scalars(select(Product).where(Product.is_active.is_(True))).all()
        if not tokens:
            return all_products

        scored = []
        for p in all_products:
            score = 0
            text = f"{p.name} {p.brand} {p.category} {' '.join(p.tags)}".lower()
            for token in tokens:
                if token in text:
                    score += 10
            if score > 0:
                scored.append((score + p.rating, p))

        scored.sort(key=lambda item: item[0], reverse=True)
        return [item[1] for item in scored] if scored else all_products

    def _products_from_retrieval(self, retrieved: list[dict[str, Any]] | list[Any]) -> list[Product]:
        products: list[Product] = []
        seen_product_ids: set[str] = set()
        for document in retrieved:
            product_id = getattr(document, "product_id", None)
            if not product_id and isinstance(document, dict):
                product_id = document.get("product_id")
            if not product_id:
                continue
            if product_id in seen_product_ids:
                continue

            product = self.db.get(Product, product_id)
            if product is not None:
                products.append(product)
                seen_product_ids.add(product_id)
        return products

    def _retrieved_document_to_dict(self, document: Any) -> dict[str, Any]:
        return {
            "product_id": document.product_id,
            "product_name": document.product_name,
            "score": document.score,
            "source": document.source,
            "content": document.content,
            "metadata": document.metadata,
        }

    def _tool_recommend_accessories(self, products: list[Product]) -> list[dict[str, Any]]:
        """Tool calling function: Maps primary products to rule-based accessories."""
        if not products:
            return []

        accessories: list[dict[str, Any]] = []

        all_products = self.db.scalars(select(Product).where(Product.is_active.is_(True))).all()

        for p in all_products:
            if "accessory" in p.tags or "mouse" in p.name.lower() or "case" in p.name.lower() or "charger" in p.name.lower() or "headphones" in p.name.lower():
                accessories.append(self._product_to_dict(p))

        return accessories[:3]

    def _product_to_dict(self, product: Product) -> dict[str, Any]:
        return {
            "id": product.id,
            "name": product.name,
            "category": product.category,
            "brand": product.brand,
            "price": product.price,
            "rating": product.rating,
            "review_count": product.review_count,
            "availability": product.availability,
            "image_url": product.image_url,
            "description": product.description,
            "features": product.features,
            "tags": product.tags,
            "popularity": product.popularity,
            "is_active": product.is_active,
            "created_at": product.created_at,
            "updated_at": product.updated_at,
        }
