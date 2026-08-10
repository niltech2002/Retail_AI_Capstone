from services.rag_service import generate_customer_insights
from services.retrieval_service import retrieve_products_by_query as retrieve_products

def customer_insights(query):
    retrieved_products = retrieve_products(query)

    if not retrieved_products:
        return "No matching products found."

    return generate_customer_insights(
        user_query=query,
        products=retrieved_products
    )