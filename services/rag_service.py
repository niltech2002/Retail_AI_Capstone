# ==========================================================
# RAG SERVICE
# Uses Retrieved Products
# Generates AI Recommendation
# ==========================================================
 
from typer import prompt

from services.ai_service import get_ai_response
 
# ==========================================================
# Build Product Context
# ==========================================================
 
def build_context(documents):
    """
    Builds context from retrieved Chroma documents.
    """
 
    if not documents:
        return "No matching products found."
 
    context = ""
 
    for doc in documents:
 
        context += f"""
{doc.page_content}
 
---------------------------------------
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


# ==========================================================
# Generate AI Product Comparison
# ==========================================================
 
def generate_comparison(product1, product2):
 
    """
    Generates an AI comparison between two retrieved products.
    """
 
    if product1 is None or product2 is None:
        return "❌ One or both products were not found in the catalog."
 
    prompt = f"""
You are an expert retail shopping assistant.
 
Compare ONLY the following two products.
 
=========================
PRODUCT 1
=========================
 
Product Name : {product1['Product_Name']}
Category     : {product1['Category']}
Brand        : {product1['Brand']}
Price        : ₹{product1['Price']}
Rating       : {product1['Rating']}
Stock        : {product1['Stock']}
Discount     : {product1['Discount']}%
Availability : {product1['Availability']}
Description  : {product1['Description']}
 
=========================
PRODUCT 2
=========================
 
Product Name : {product2['Product_Name']}
Category     : {product2['Category']}
Brand        : {product2['Brand']}
Price        : ₹{product2['Price']}
Rating       : {product2['Rating']}
Stock        : {product2['Stock']}
Discount     : {product2['Discount']}%
Availability : {product2['Availability']}
Description  : {product2['Description']}
 
=========================
TASK
=========================
 
Compare:
 
• Features
• Price
• Rating
• Availability
• Pros
• Cons
• Best Value for Money
 
Finally provide:
 
✅ Overall Winner
 
Return the answer in clean markdown.
"""
 
    return get_ai_response(prompt)

# ==========================================================
# Generate ASK_AI
# ==========================================================

def generate_answer(user_query, products):
    """
    Generates an answer using retrieved products.
    """
 
    context = build_context(products)

    prompt = f"""
You are an intelligent Retail Shopping Assistant.
 
Use ONLY the information below.
 
Do NOT invent products.
 
=========================
PRODUCT CATALOG
=========================
 
{context}
 
=========================
USER QUESTION
=========================
 
{user_query}
 
=========================
TASK
=========================
 
Answer the user's question using only the catalog.
 
If the answer isn't available in the catalog,
say so.
 
Return the response in markdown.
"""

    return get_ai_response(prompt)



# ==========================================================
# Generate CUSTOMER INSIGHTS
# ==========================================================

def generate_customer_insights(user_query, products):
 
    context = build_context(products)
    prompt = f"""
 You are an intelligent Retail Analytics Assistant.
 
Use ONLY the product information provided below.
 
Do NOT invent products or statistics.
 
=========================
PRODUCT CATALOG
=========================
 
{context}
 
=========================
USER REQUEST
=========================
 
{user_query}
 
=========================
TASK
=========================
 
Generate customer insights based only on the retrieved products.
 
Include:
- Popular products
- Highest-rated products
- Price trends
- Categories
- Discounts
- Stock availability
- Buying suggestions
 
Return the response in markdown.
    """
    return get_ai_response(prompt)