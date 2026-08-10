from __future__ import annotations

import re
from dataclasses import dataclass
from hashlib import blake2b
import logging
from pathlib import Path
from typing import Any

from sqlalchemy.orm import Session

from app.core.config import settings
from app.core.synthetic_data import load_faq_documents

from app.models.product import Product


logger = logging.getLogger(__name__)


try:
    import chromadb
except ImportError:
    chromadb = None


@dataclass(frozen=True)
class RetrievedDocument:
    product_id: str
    product_name: str
    score: float
    source: str
    content: str
    metadata: dict[str, Any]


class RAGService:
    _collection: Any = None
    _document_signature: tuple[str, ...] | None = None
    _embedding_name: str | None = None

    def __init__(self, db: Session) -> None:
        self.db = db
        self._embedding_function = self._build_embedding_function()

    def retrieve(self, query: str, limit: int = 4) -> list[RetrievedDocument]:
        vector_results = self._retrieve_from_chroma(query, limit)
        return vector_results if vector_results else self._retrieve_with_rules(query, limit)

    def _retrieve_from_chroma(self, query: str, limit: int) -> list[RetrievedDocument]:
        try:
            collection = self._ensure_collection()
            if collection is None:
                return []

            response = collection.query(
                query_texts=[query],
                n_results=limit,
                include=["documents", "metadatas", "distances"],
            )
            documents = response.get("documents", [[]])[0]
            metadatas = response.get("metadatas", [[]])[0]
            distances = response.get("distances", [[]])[0]

            results: list[RetrievedDocument] = []
            for document, metadata, distance in zip(documents, metadatas, distances):
                score = max(0.0, 1.0 - float(distance))
                results.append(
                    RetrievedDocument(
                        product_id=str(metadata.get("product_id") or metadata.get("doc_id")),
                        product_name=str(metadata.get("product_name", metadata.get("title", "Knowledge Document"))),
                        score=round(score, 4),
                        source=str(metadata.get("source", metadata.get("title", "Knowledge Document"))),
                        content=str(document),
                        metadata=dict(metadata),
                    )
                )
            return results
        except Exception as exc:
            logger.warning("Vector retrieval unavailable, using rule fallback. Error: %s", exc)
            return []

    def _ensure_collection(self) -> Any:
        if chromadb is None:
            return None

        documents = self._knowledge_documents()
        signature = tuple(item["id"] for item in documents)
        embedding_name = self._embedding_function.name()
        if (
            RAGService._collection is not None
            and RAGService._document_signature == signature
            and RAGService._embedding_name == embedding_name
        ):
            return RAGService._collection

        Path(settings.vector_store_dir).mkdir(parents=True, exist_ok=True)
        client = chromadb.PersistentClient(path=settings.vector_store_dir)
        try:
            client.delete_collection(name="retail_assistant_knowledge")
        except Exception:
            pass
        collection = client.get_or_create_collection(
            name="retail_assistant_knowledge",
            embedding_function=self._embedding_function,
        )
        collection.add(
            ids=[item["id"] for item in documents],
            documents=[item["content"] for item in documents],
            metadatas=[item["metadata"] for item in documents],
        )
        RAGService._collection = collection
        RAGService._document_signature = signature
        RAGService._embedding_name = embedding_name
        return collection

    def _build_embedding_function(self) -> Any:
        if (settings.llm_provider or "").lower().strip() == "azure":
            endpoint = settings.azure_openai_endpoint.strip()
            api_key = settings.azure_openai_api_key.strip()
            deployment = settings.azure_openai_embedding_deployment.strip()
            if endpoint and api_key and deployment:
                try:
                    return AzureOpenAIEmbeddingFunction(
                        endpoint=endpoint,
                        api_key=api_key,
                        api_version=settings.azure_openai_api_version.strip(),
                        deployment=deployment,
                    )
                except Exception as exc:
                    logger.warning("Failed to initialize Azure embedding model. Using local embeddings. Error: %s", exc)
            else:
                logger.warning(
                    "Azure embedding selected but config missing. Set AZURE_OPENAI_ENDPOINT, "
                    "AZURE_OPENAI_API_KEY, AZURE_OPENAI_EMBEDDING_DEPLOYMENT. Using local embeddings."
                )
        return LocalHashEmbeddingFunction()

    def _knowledge_documents(self) -> list[dict[str, Any]]:
        documents = []
        products = self.db.query(Product).filter(Product.is_active.is_(True)).all()
        for product in products:
            documents.append(
                {
                    "id": f"product::{product.id}",
                    "content": self._build_document(product),
                    "metadata": {
                        "doc_id": product.id,
                        "product_id": product.id,
                        "product_name": product.name,
                        "title": product.name,
                        "source": f"{product.name} catalog entry",
                        "doc_type": "product",
                        "category": product.category,
                        "brand": product.brand,
                    },
                }
            )

        for faq in load_faq_documents():
            documents.append(
                {
                    "id": f"faq::{faq['id']}",
                    "content": f"FAQ: {faq['question']} Answer: {faq['answer']}",
                    "metadata": {
                        "doc_id": faq["id"],
                        "product_id": faq.get("product_id", faq["id"]),
                        "product_name": faq.get("title", faq["question"]),
                        "title": faq["question"],
                        "source": f"FAQ::{faq['question']}",
                        "doc_type": "faq",
                        "category": faq.get("category", "General"),
                        "brand": faq.get("brand", "General"),
                    },
                }
            )
        return documents

    def _retrieve_with_rules(self, query: str, limit: int) -> list[RetrievedDocument]:
        products = self.db.query(Product).filter(Product.is_active.is_(True)).all()
        tokens = self._tokenize(query)
        budget = self._extract_budget(query)
        scored: list[RetrievedDocument] = []
        for product in products:
            score = self._score_product(product, tokens, budget)
            if score <= 0:
                continue
            scored.append(
                RetrievedDocument(
                    product_id=product.id,
                    product_name=product.name,
                    score=score,
                    source=f"{product.name} catalog entry",
                    content=self._build_document(product),
                    metadata={
                        "brand": product.brand,
                        "category": product.category,
                        "price": product.price,
                        "rating": product.rating,
                        "availability": product.availability,
                        "features": product.features,
                        "tags": product.tags,
                    },
                )
            )
        scored.sort(key=lambda item: item.score, reverse=True)
        return scored[:limit]

    def _score_product(self, product: Product, tokens: list[str], budget: float | None) -> float:
        searchable_fields = {
            "name": self._tokenize(product.name),
            "brand": self._tokenize(product.brand),
            "category": self._tokenize(product.category),
            "description": self._tokenize(product.description),
            "features": self._tokenize(" ".join(product.features)),
            "tags": self._tokenize(" ".join(product.tags)),
        }

        score = 0.0
        keyword_hits = 0
        for token in tokens:
            if token in searchable_fields["name"]:
                score += 6.0
                keyword_hits += 1
            if token in searchable_fields["brand"]:
                score += 5.0
                keyword_hits += 1
            if token in searchable_fields["category"]:
                score += 4.0
                keyword_hits += 1
            if token in searchable_fields["tags"]:
                score += 4.0
                keyword_hits += 1
            if token in searchable_fields["features"]:
                score += 3.0
                keyword_hits += 1
            if token in searchable_fields["description"]:
                score += 2.0
                keyword_hits += 1

        if tokens and keyword_hits == 0:
            return 0.0

        score += min(product.rating, 5.0)
        score += product.popularity / 100.0

        if budget is not None:
            if product.price <= budget:
                score += 6.0
            else:
                score -= min((product.price - budget) / 10000.0, 6.0)

        return round(score, 3)

    def _build_document(self, product: Product) -> str:
        features = ", ".join(product.features)
        tags = ", ".join(product.tags)
        return (
            f"Product: {product.name}. "
            f"Brand: {product.brand}. "
            f"Category: {product.category}. "
            f"Price: ₹{product.price:,.0f}. "
            f"Rating: {product.rating:.1f}/5 from {product.review_count} reviews. "
            f"Availability: {product.availability}. "
            f"Description: {product.description}. "
            f"Features: {features}. "
            f"Tags: {tags}."
        )

    def _extract_budget(self, query: str) -> float | None:
        match = re.search(r"(?:under|below|less than|max(?:imum)?|budget(?: of)?)\s*₹?\s*([\d,]+)", query, re.IGNORECASE)
        if not match:
            match = re.search(r"₹\s*([\d,]+)", query)
        if not match:
            return None

        value = match.group(1).replace(",", "")
        return float(value) if value.isdigit() else None

    def _tokenize(self, text: str) -> list[str]:
        return [token for token in re.findall(r"[a-z0-9]+", text.lower()) if len(token) > 1]


class LocalHashEmbeddingFunction:
    def name(self) -> str:
        return "retail_local_hash_embedding"

    def __call__(self, input: list[str]) -> list[list[float]]:
        return [self._embed(text) for text in input]

    def embed_documents(self, input: list[str]) -> list[list[float]]:
        return self.__call__(input)

    def embed_query(self, input: list[str]) -> list[list[float]]:
        return self.__call__(input)

    def _embed(self, text: str, dimensions: int = 64) -> list[float]:
        vector = [0.0] * dimensions
        tokens = [token for token in re.findall(r"[a-z0-9]+", text.lower()) if token]
        for token in tokens:
            digest = blake2b(token.encode("utf-8"), digest_size=8).digest()
            bucket = int.from_bytes(digest[:4], "big") % dimensions
            sign = 1.0 if digest[4] % 2 == 0 else -1.0
            vector[bucket] += sign
        norm = sum(value * value for value in vector) ** 0.5 or 1.0
        return [value / norm for value in vector]


class AzureOpenAIEmbeddingFunction:
    def __init__(
        self,
        endpoint: str,
        api_key: str,
        api_version: str,
        deployment: str,
    ) -> None:
        from langchain_openai import AzureOpenAIEmbeddings

        self._deployment = deployment
        self._embeddings = AzureOpenAIEmbeddings(
            azure_endpoint=endpoint,
            api_key=api_key,
            api_version=api_version,
            azure_deployment=deployment,
        )

    def name(self) -> str:
        return f"azure_openai::{self._deployment}"

    def __call__(self, input: list[str]) -> list[list[float]]:
        return self._embeddings.embed_documents(input)

    def embed_documents(self, input: list[str]) -> list[list[float]]:
        return self._embeddings.embed_documents(input)

    def embed_query(self, input: list[str]) -> list[list[float]]:
        if not input:
            return []
        return [self._embeddings.embed_query(text) for text in input]