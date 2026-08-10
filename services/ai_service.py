#from langchain_openai import AzureChatOpenAI
import pandas as pd
import traceback
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from services.llm_service import get_ai_response
from services.recommendation_service import recommend_products as retrieve_products
from services.rag_service import generate_recommendation
from services.llm_service import llm
 


#load rag dataset
products=pd.read_csv("data/product_catalog_300_products.csv")
 
 
 
 
 
# ==========================================================
# Test Connection
# ==========================================================
 
def test_connection():
 
    try:
 
        response = llm.invoke(
            "Introduce yourself in one short sentence."
        )
 
        print("\n✅ Connection Successful!\n")
        print(response.content)
 
    except Exception:
 
        print("\n❌ Connection Failed\n")
        traceback.print_exc()
 
 
# ==========================================================
# Main
# ==========================================================
 
if __name__ == "__main__":
    test_connection()
 