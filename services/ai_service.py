from langchain_anthropic import ChatAnthropic
import traceback
from config.settings import (
    API_KEY,
    BASE_URL,
    MODEL_NAME,
    TEMPERATURE,
    MAX_TOKENS,
    STREAMING,
)
 
# ==================== Initialize LLM ====================
 
llm = ChatAnthropic(
    api_key=API_KEY,
    model=MODEL_NAME,
    base_url=BASE_URL,
    temperature=TEMPERATURE,
    max_tokens=MAX_TOKENS,
    streaming=STREAMING,
)
 
# ==================== Test Connection ====================
 
def test_connection():
    try:
        response = llm.invoke("Introduce yourself in one short sentence.")
 
        print("\n✅ Connection Successful!\n")
        print(response.content)
 
    except Exception as e:
        print("\n❌ Connection Failed\n")
        traceback.print_exc()
        print(e)
 
 
if __name__ == "__main__":
    test_connection()