# ==========================================================
# RAG SERVICE
# Uses Retrieved Products
# Generates AI Recommendation
# ==========================================================
 
from services.ai_service import get_ai_response
 
# ==========================================================
# Build Product Context
# ==========================================================
 
def build_context(products):
 
    """
    Converts the retrieved products into
    a context for Azure OpenAI.
    """
 
    if products.empty:
        return "No matching products found."
 
    context = ""
 
    for _, row in products.iterrows():
 
        context += f"""
Product Name : {row['Product_Name']}
Category     : {row['Category']}
Brand        : {row['Brand']}
Price        : ₹{row['Price']}
Rating       : {row['Rating']}
Stock        : {row['Stock']}
Discount     : {row['Discount']}%
Availability : {row['Availability']}
Description  : {row['Description']}
 
--------------------------------------------
 
"""
 
    return context
 
# ==========================================================
# Generate AI Recommendation
# ==========================================================
 
def generate_recommendation(user_query, products):
 
    """
    Sends retrieved products to Azure OpenAI
    and generates a recommendation.
    """
 
    context = build_context(products)
 
    prompt = f"""
You are an intelligent Retail Shopping Assistant.
 
Use ONLY the product information provided below.
 
Do NOT invent products.
 
Do NOT recommend products that are not present.
 
=========================
PRODUCT CATALOG
=========================
 
{context}
 
=========================
USER QUERY
=========================
 
{user_query}
 
=========================
TASK
=========================
 
Recommend the best matching products.
 
For every recommendation provide:
 
• Product Name
• Brand
• Category
• Price
• Rating
• Discount
• Availability
• Why this product is suitable
 
Finally provide:
 
✔ Best Overall Recommendation
 
Return the response in proper markdown.
"""
 
    return get_ai_response(prompt)