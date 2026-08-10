# # ==========================================================
# # Product Comparison
# # ==========================================================
 
# from services.llm_service import get_ai_response


# def compare_products(product1, product2):
#     prompt = f"""
# Compare these two products.
 
# Product 1:
# {product1}
 
# Product 2:
# {product2}
 
# Compare:
 
# - Features
# - Pros
# - Cons
# - Price
# - Performance
# - Final Recommendation
 
# Return the answer as a markdown table.
# """
 
#     return get_ai_response(prompt)

 # ==========================================================
 # Comparison Service
 # Retrieves Products
 # Sends them to RAG
 # ==========================================================
 
from services.recommendation_service import get_product_by_name
from services.rag_service import generate_comparison
 
 
# ==========================================================
# Compare Products
# ==========================================================
 
def compare_products(product1, product2):
 
    """
    Compare two products using
    Retrieval Augmented Generation.
    """
 
    # ----------------------------------------
    # Retrieve Product 1
    # ----------------------------------------
 
    product_1 = get_product_by_name(product1)
 
    # ----------------------------------------
    # Retrieve Product 2
    # ----------------------------------------
 
    product_2 = get_product_by_name(product2)
 
    # ----------------------------------------
    # Validate
    # ----------------------------------------
 
    if product_1 is None:
        return f"❌ '{product1}' not found in product catalog."
 
    if product_2 is None:
        return f"❌ '{product2}' not found in product catalog."
 
    # ----------------------------------------
    # Generate AI Comparison
    # ----------------------------------------
 
    return generate_comparison(
        product_1,
        product_2
    )