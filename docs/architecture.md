# Retail AI Assistant Architecture

## Solution Overview

```mermaid
flowchart LR
    User[End User] --> UI[Streamlit UI]
    UI --> API[FastAPI Backend]
    API --> Agent[LangGraph Retail Agent]
    Agent --> RAG[Chroma RAG Service]
    RAG --> Catalog[Synthetic Product Catalog]
    RAG --> FAQ[Synthetic FAQ Knowledge Base]
    API --> Insights[Customer Insight Service]
    Insights --> Interactions[Synthetic Customer Interaction Data]
    Agent --> LLM[Managed LLM Endpoint\nAzure OpenAI / Bedrock / Vertex AI]
    API --> Logs[Monitoring + Logs]
```

## Cloud Deployment Design

```mermaid
flowchart TB
    Browser --> AppService[Streamlit App Service / Container App]
    AppService --> APIGateway[API Gateway / Load Balancer]
    APIGateway --> FastAPIService[FastAPI Container]
    FastAPIService --> ManagedLLM[Managed LLM Endpoint]
    FastAPIService --> VectorDB[Managed Vector DB or Chroma Volume]
    FastAPIService --> SQL[(Transactional Product DB)]
    FastAPIService --> Observability[Logs, Metrics, Traces]
    Observability --> Dashboard[Ops Dashboard]
```

## Monitoring and Responsible AI Baseline

- Log query text hash, route, latency, retrieved source IDs, and status code.
- Track prompt version, response version, and evaluation dataset version in release notes or CI metadata.
- Expose citations in user responses using returned source labels.
- Return fallback answers when retrieval finds weak evidence.
- Keep all data synthetic; do not store raw personal data in logs.
- Require human review for high-risk merchandising claims or policy-sensitive responses.