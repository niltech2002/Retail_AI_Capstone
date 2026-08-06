import logging
import os
from typing import Any

from app.core.config import settings

logger = logging.getLogger(__name__)


class LLMService:
    def __init__(self) -> None:
        self.api_key = settings.openai_api_key or os.getenv("OPENAI_API_KEY", "")
        self.model_name = settings.llm_model
        self.temperature = settings.llm_temperature
        self.provider = (settings.llm_provider or "openai").lower().strip()
        self._llm = None

        try:
            if self.provider == "azure":
                self._llm = self._build_azure_chat_model()
                if self._llm is not None:
                    logger.info("Initialized Azure OpenAI chat deployment: %s", settings.azure_openai_chat_deployment)
            elif self.api_key:
                from langchain_openai import ChatOpenAI

                self._llm = ChatOpenAI(
                    model=self.model_name,
                    temperature=self.temperature,
                    api_key=self.api_key,
                )
                logger.info("Initialized OpenAI chat model: %s", self.model_name)
            else:
                logger.info("OPENAI_API_KEY not configured. Falling back to rule-based responses.")
        except Exception as e:
            logger.warning("Failed to initialize managed chat model: %s. Falling back to rule-based engine.", e)
            self._llm = None

    def _build_azure_chat_model(self) -> Any:
        endpoint = settings.azure_openai_endpoint.strip()
        api_key = settings.azure_openai_api_key.strip()
        deployment = settings.azure_openai_chat_deployment.strip()
        api_version = settings.azure_openai_api_version.strip()

        if not endpoint or not api_key or not deployment:
            logger.warning(
                "Azure OpenAI chat is selected but endpoint/key/deployment is missing. "
                "Set AZURE_OPENAI_ENDPOINT, AZURE_OPENAI_API_KEY, AZURE_OPENAI_CHAT_DEPLOYMENT."
            )
            return None

        from langchain_openai import AzureChatOpenAI

        # gpt-5.6-sol and similar o-series models only accept the default temperature (1)
        return AzureChatOpenAI(
            azure_endpoint=endpoint,
            api_key=api_key,
            api_version=api_version,
            azure_deployment=deployment,
        )

    def classify_intent(self, message: str) -> str:
        """Classify user prompt into intent category using LLM or rule engine."""
        lowered = message.lower()

        if any(w in lowered for w in ["compare", "vs", "difference", "better than", "versus"]):
            return "comparison"
        elif any(w in lowered for w in ["recommend", "suggest", "looking for", "best product", "top rated", "accessory", "accessories"]):
            return "recommendation"
        elif any(w in lowered for w in ["insight", "review", "sentiment", "feedback", "rating pattern", "customer opinion"]):
            return "insights"
        elif any(w in lowered for w in ["price", "specs", "specification", "in stock", "brand", "details"]):
            return "product_info"

        if self._llm:
            try:
                from langchain_core.messages import SystemMessage, HumanMessage
                prompt = [
                    SystemMessage(content="You are an intent classifier for a retail shopping assistant. Classify the user query into exactly one of these labels: recommendation, comparison, insights, product_info, general. Reply with ONLY the label name."),
                    HumanMessage(content=message)
                ]
                response = self._llm.invoke(prompt)
                label = response.content.strip().lower()
                if label in ["recommendation", "comparison", "insights", "product_info", "general"]:
                    return label
            except Exception as e:
                logger.error(f"LLM intent classification error: {e}")

        return "general"

    def generate_recommendation_summary(self, query: str, products: list[dict], accessories: list[dict]) -> str:
        """Synthesize product recommendations & rule-based accessory bundles."""
        if self._llm:
            try:
                from langchain_core.messages import SystemMessage, HumanMessage
                prod_names = ", ".join([p.get("name", "Product") for p in products[:3]])
                acc_names = ", ".join([a.get("name", "Accessory") for a in accessories[:3]])
                sys_msg = (
                    "You are a helpful retail recommendation assistant. "
                    "Synthesize a friendly shopping recommendation highlighting the main products "
                    "and suggested accessories."
                )
                user_msg = f"Query: '{query}'. Main products: [{prod_names}]. Recommended accessories: [{acc_names}]."
                res = self._llm.invoke([SystemMessage(content=sys_msg), HumanMessage(content=user_msg)])
                return res.content.strip()
            except Exception as e:
                logger.error(f"LLM recommendation summary error: {e}")

        if not products:
            return f"I couldn't find exact matches for '{query}'. Try adjusting price or category filters."

        top = products[0]
        acc_text = ""
        if accessories:
            acc_names = ", ".join([a["name"] for a in accessories[:3]])
            acc_text = f" Suggested accessories include: {acc_names}."

        return (
            f"Based on '{query}', our top recommendation is **{top['name']}** ({top['brand']}) "
            f"priced at ₹{top['price']:,.0f} with a {top['rating']}⭐ rating.{acc_text}"
        )

    def generate_comparison_summary(self, product_1: dict, product_2: dict, winner: str, feature_rows: list[dict]) -> str:
        """Generate comparison summary using LLM or structured rules."""
        if self._llm:
            try:
                from langchain_core.messages import SystemMessage, HumanMessage
                sys_msg = (
                    "You are a retail product comparison expert. Provide a concise evaluation "
                    "highlighting key differences, strengths, and winner rationale."
                )
                user_msg = (
                    f"Product 1: {product_1.get('name')} (Price: ₹{product_1.get('price')}, Rating: {product_1.get('rating')}). "
                    f"Product 2: {product_2.get('name')} (Price: ₹{product_2.get('price')}, Rating: {product_2.get('rating')}). "
                    f"Winner determined: {winner}."
                )
                res = self._llm.invoke([SystemMessage(content=sys_msg), HumanMessage(content=user_msg)])
                return res.content.strip()
            except Exception as e:
                logger.error(f"LLM comparison error: {e}")

        if winner == "tie":
            return (
                f"**{product_1['name']}** and **{product_2['name']}** are evenly matched. "
                "Choose based on brand preference or specific form-factor needs."
            )

        return (
            f"**{winner}** emerges as the overall winner based on user rating, feature set, and value for price."
        )

    def generate_insights_summary(self, sentiment_overview: dict[str, Any], top_complaints: list[str], top_positives: list[str]) -> str:
        """Generate customer insights and review sentiment summary."""
        if self._llm:
            try:
                from langchain_core.messages import SystemMessage, HumanMessage
                sys_msg = "You are a customer feedback and retail analytics AI. Summarize customer review trends."
                user_msg = f"Sentiment Overview: {sentiment_overview}. Top Positives: {top_positives}. Top Complaints: {top_complaints}."
                res = self._llm.invoke([SystemMessage(content=sys_msg), HumanMessage(content=user_msg)])
                return res.content.strip()
            except Exception as e:
                logger.error(f"LLM insights summary error: {e}")

        pos_str = ", ".join(top_positives) if top_positives else "High build quality, fast delivery"
        neg_str = ", ".join(top_complaints) if top_complaints else "Packaging damages, minor battery drain"
        return (
            f"Customer Feedback Insights: Customers frequently praise {pos_str}. "
            f"Areas for vendor improvement include {neg_str}."
        )

    def generate_chat_response(self, message: str, context: dict[str, Any]) -> tuple[str, list[str], list[str]]:
        """Generate natural language chat response with follow-up suggestions."""
        intent = context.get("intent", "general")
        products = context.get("products", [])
        recommendations = context.get("recommendations", [])
        accessories = context.get("accessories", [])
        retrieval_context = context.get("retrieval_context", [])

        sources = [item.get("source", item.get("product_name", "Catalog")) for item in retrieval_context[:3]]
        if not sources:
            sources = [p.get("name", "Product") for p in (products + recommendations)[:3]]

        follow_ups = [
            "Would you like to compare this item with alternatives?",
            "Do you want to see accessory recommendations?",
            "Should I filter products by budget or rating?",
        ]

        if self._llm:
            try:
                from langchain_core.messages import SystemMessage, HumanMessage
                sys_prompt = (
                    f"You are the Retail AI Shopping Assistant. Context Intent: {intent}. "
                    f"Products found: {[p.get('name') for p in products[:3]]}. "
                    f"Retrieved context: {[item.get('content') for item in retrieval_context[:2]]}. "
                    "Provide a polite, accurate, and helpful response. "
                    "Important: If the user asks anything unrelated to retail shopping or this catalog, "
                    "do not answer that topic. Instead, briefly state scope and ask a retail-focused follow-up."
                )
                res = self._llm.invoke([SystemMessage(content=sys_prompt), HumanMessage(content=message)])
                return res.content.strip(), sources, follow_ups
            except Exception as e:
                logger.error(f"LLM chat response error: {e}")

        if products:
            top = products[0]
            reply = (
                f"Based on **'{message}'**, I recommend **{top.get('name')}** "
                f"by {top.get('brand')} — ₹{top.get('price'):,.0f} · {top.get('rating')}⭐ · {top.get('availability', 'Check availability')}. "
                f"{top.get('description', '')}"
            )
            if accessories:
                accs = ", ".join([a.get('name') for a in accessories[:2]])
                reply += f"\n\nYou may also consider these accessories: **{accs}**."
            if len(products) > 1:
                others = ", ".join([p.get('name') for p in products[1:3]])
                reply += f"\n\nOther matches: {others}."
        else:
            reply = f"I searched the catalog for **'{message}'** but found no exact matches. Try a broader term or different category."

        return reply, sources, follow_ups
