# 🤖 Our Additions (LLM & LangGraph Agent System)

```text
backend/
└── app/
    ├── core/
    │   └── config.py
    │       └── [UPDATED] Added LLM & OpenAI settings
    │
    ├── requirements.txt
    │   └── [UPDATED] Added LangGraph, LangChain, and OpenAI dependencies
    │
    └── services/
        ├── langgraph_agent.py
        │   └── [NEW] LangGraph state machine with tool calling
        │
        ├── llm_service.py
        │   └── [NEW] LangChain ChatOpenAI integration with fallback engine
        │
        ├── chat_service.py
        │   └── [UPDATED] Connected `/api/v1/chat` endpoint to the LangGraph agent
        │
        ├── recommendation_service.py
        │   └── [UPDATED] Added LLM tool-calling logic for accessory recommendations
        │
        ├── comparison_service.py
        │   └── [UPDATED] Connected product comparison workflow to the LLM
        │
        └── ai_service.py
            └── [UPDATED] Enabled LLM-powered recommendations, Q&A, and response summaries
```
