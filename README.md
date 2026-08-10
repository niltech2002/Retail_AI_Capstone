# Retail AI Assistant Capstone

Retail and e-commerce domain capstone project with a Streamlit frontend and FastAPI backend. The system supports product search, recommendations, comparisons, AI chat, and customer insights using retrieval-augmented generation over synthetic catalog and FAQ data.

## Key Capabilities

- Product discovery with filters for query, category, price, and rating.
- Recommendation workflow with dataset-grounded responses.
- Side-by-side product comparison with feature table and winner summary.
- AI chat assistant constrained to retail catalog scope.
- Customer insights based on synthetic interaction data.
- Feedback capture and summary endpoint for quality tracking.
- Docker support for running frontend and backend together.

## Project Architecture

### Runtime Flow

```mermaid
flowchart LR
    U[User] --> S[Streamlit Frontend]
    S --> F[FastAPI Backend]
    F --> A[LangGraph Retail Agent]
    A --> R[RAG Service]
    R --> C[Product Catalog Data]
    R --> Q[FAQ Data]
    F --> I[Insight Service]
    I --> X[Customer Interactions Data]
    A --> L[LLM Service\nAzure OpenAI or OpenAI]
```

### Components

- Frontend: Streamlit pages and reusable UI components.
- Backend API: FastAPI endpoints under api v1.
- Services: Product, recommendation, comparison, chat, feedback, and insights.
- Agent Layer: LangGraph orchestration and intent-based tool routing.
- Retrieval: Chroma-based vector retrieval with rule fallback.
- Data: Synthetic JSON datasets in data folder.

Architecture reference: [docs/architecture.md](docs/architecture.md)

## Repository Structure

```text
.
|-- app.py
|-- home.py
|-- pages/
|-- components/
|-- styles/
|-- utils/
|-- data/
|-- backend/
|   |-- main.py
|   |-- requirements.txt
|   |-- app/
|-- docs/
|-- Dockerfile
|-- docker-compose.yml
|-- requirements.txt
```

## Setup

### 1) Frontend dependencies

Install frontend dependencies from [requirements.txt](requirements.txt).

### 2) Backend dependencies

Install backend dependencies from [backend/requirements.txt](backend/requirements.txt).

### 3) Environment

Copy values from .env.example into .env and set model credentials if using managed LLM providers.

Required variable for local integration:

- RETAIL_AI_BACKEND_URL=http://127.0.0.1:8000

### 4) Run backend

From backend folder:

python -m uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload

### 5) Run frontend

From project root:

python -m streamlit run app.py

## API Endpoints

- POST /api/v1/chat
- POST /api/v1/recommendations
- POST /api/v1/comparisons
- GET /api/v1/products
- GET /api/v1/products/meta/categories
- GET /api/v1/insights
- POST /api/v1/feedback
- GET /api/v1/feedback/summary

API contract reference: [backend/API_CONTRACT.md](backend/API_CONTRACT.md)

## Azure Deployment

This repo includes deployment scripts for Azure Container Apps:

- PowerShell script: [deploy/azure-container-apps.ps1](deploy/azure-container-apps.ps1)
- Bash script: [deploy/azure-container-apps.sh](deploy/azure-container-apps.sh)

### Prerequisites

- Azure subscription with permission to create Resource Group, ACR, and Container Apps.
- Azure CLI available (or use Azure Cloud Shell, recommended).
- Azure OpenAI credentials if MOCK_AI_ENABLED is false.

### Recommended (Cloud Shell)

1. Open Azure Cloud Shell in Bash mode.
2. Clone this repository.
3. Export your Azure OpenAI key in Cloud Shell terminal:
    export AZURE_OPENAI_API_KEY="your-key"
4. Run deployment script:

    bash deploy/azure-container-apps.sh <resource-group> <location> <acr-name> <container-apps-env> <backend-app> <frontend-app> [subscription-id]

Example:

    bash deploy/azure-container-apps.sh retail-ai-rg eastus retailaiacr retail-ai-env retail-ai-backend retail-ai-frontend

### Local PowerShell

1. Ensure Azure CLI is installed and authenticated.
2. Set key in environment:
    $env:AZURE_OPENAI_API_KEY="your-key"
3. Run:

    .\deploy\azure-container-apps.ps1 -ResourceGroup retail-ai-rg -Location eastus -AcrName retailaiacr -ContainerAppsEnv retail-ai-env -BackendApp retail-ai-backend -FrontendApp retail-ai-frontend -AzureOpenAiEndpoint "https://<your-resource>.services.ai.azure.com"

### Notes

- Frontend is configured with RETAIL_AI_BACKEND_URL pointing to deployed backend URL.
- Backend CORS is updated automatically to include frontend URL.
- Current project uses local SQLite and local vector store paths; for production-grade persistence, switch to managed database and persistent storage.

## Data and Scope Policy

- Assistant answers are constrained to retail and dataset-supported content.
- Out-of-scope questions are declined politely.
- Product and insight responses are based on available synthetic dataset records.

## Troubleshooting

- If frontend shows request errors, verify backend is running on port 8000.
- If responses are slow, retry; recommendation and comparison now use extended request timeouts.
- If product updates are not visible, restart backend; startup seeding performs upsert.

## Notes

- This repository currently uses synthetic data only.
- Responsible AI and LLMOps checklist: [docs/llmops_and_responsible_ai.md](docs/llmops_and_responsible_ai.md)
