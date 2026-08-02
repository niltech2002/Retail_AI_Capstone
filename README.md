🤖 OUR ADDITIONS (LLM & LangGraph Agent System)
    └── backend/app/
        ├── core/config.py          # [UPDATED] Added LLM & OpenAI settings
        ├── requirements.txt        # [UPDATED] Added langgraph, langchain, openai
        └── services/
            ├── langgraph_agent.py  # [NEW] LangGraph State Machine & Tool Calling
            ├── llm_service.py      # [NEW] LangChain ChatOpenAI & Fallback Engine
            ├── chat_service.py     # [UPDATED] Connected /api/v1/chat to LangGraph agent
            ├── recommendation_service.py # [UPDATED] Added tool-calling accessory rules
            ├── comparison_service.py # [UPDATED] Connected product comparison to LLM
            └── ai_service.py       # [UPDATED] Connected recommendation/Q&A summaries to LLM
