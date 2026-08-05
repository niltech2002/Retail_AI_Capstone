#from langchain_openai import AzureChatOpenAI
import pandas as pd
import traceback
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from services.llm_service import get_ai_response
from services.recommendation_service import recommend_products as retrieve_products
from services.rag_service import generate_recommendation
 


#load rag dataset
products=pd.read_csv("product_catalog_300_products.csv")
 
 
 

# ==========================================================
# Product Recommendation
# ==========================================================
 
def recommend_products(product, category, rating, price):
    """
    Generates AI recommendations using:
    1. Product Retrieval
    2. RAG
    3. Azure OpenAI
    """
 
    try:
 
        # ----------------------------------------
        # Retrieve products from catalog
        # ----------------------------------------
 
        retrieved_products = retrieve_products(
            product=product,
            category=category,
            rating=rating,
            price=price
        )
 
        if retrieved_products.empty:
 
            return """
❌ No matching products found.
 
Try:
 
- Different keyword
- Lower rating
- Different category
- Different price range
"""
 
        # ----------------------------------------
        # Build user query
        # ----------------------------------------
 
        user_query = f"""
Product : {product}
 
Category : {category}
 
Minimum Rating : {rating}
 
Price Range : {price}
"""
 
        # ----------------------------------------
        # Generate AI Recommendation
        # ----------------------------------------
 
        response = generate_recommendation(
            user_query=user_query,
            products=retrieved_products
        )
 
        return response
 
    except Exception as e:
 
        traceback.print_exc()
 
        return f"❌ Recommendation Failed\n\n{e}"
 
 
# ==========================================================
# Product Comparison
# ==========================================================
 
def compare_products(product1, product2):
    prompt = f"""
Compare these two products.
 
Product 1:
{product1}
 
Product 2:
{product2}
 
Compare:
 
- Features
- Pros
- Cons
- Price
- Performance
- Final Recommendation
 
Return the answer as a markdown table.
"""
 
    return get_ai_response(prompt)
 
 
# ==========================================================
# Customer Insights
# ==========================================================
 
def customer_insights(review):
    prompt = f"""
Analyze the following customer review.
 
Review:
{review}
 
Provide:
 
- Overall Sentiment
- Positive Points
- Negative Points
- Suggestions
- Summary
"""
 
    return get_ai_response(prompt)
 
 
# ==========================================================
# Ask AI
# ==========================================================
 
def ask_ai(question):
    prompt = f"""
Answer the following retail-related question.
 
Question:
{question}
"""
 
    return get_ai_response(prompt)
 
 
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
 