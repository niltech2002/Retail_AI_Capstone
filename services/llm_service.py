from langchain_openai import AzureChatOpenAI
import traceback


from config.settings import (
    AZURE_OPENAI_API_KEY,
    AZURE_OPENAI_ENDPOINT,
    AZURE_OPENAI_DEPLOYMENT,
    AZURE_OPENAI_API_VERSION,
    TEMPERATURE,
    MAX_TOKENS,
    STREAMING,
)

# ==========================================================
# Initialize Azure OpenAI LLM
# ==========================================================
 
llm = AzureChatOpenAI(
    api_key=AZURE_OPENAI_API_KEY,
    azure_endpoint=AZURE_OPENAI_ENDPOINT,
    azure_deployment=AZURE_OPENAI_DEPLOYMENT,
    api_version=AZURE_OPENAI_API_VERSION,
    temperature=TEMPERATURE,
    max_tokens=MAX_TOKENS,
    streaming=STREAMING,
)

# ==========================================================
# Generic AI Response Function
# ==========================================================
 
def get_ai_response(prompt: str) -> str:
    """
    Sends a prompt to Azure OpenAI and returns the response.
    """
 
    try:
        response = llm.invoke(prompt)
        return response.content
 
    except Exception:
        traceback.print_exc()
        return "❌ Unable to generate response."