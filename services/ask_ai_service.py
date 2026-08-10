from services.retrieval_service import retrieve_products_by_query as retrieve_products
from services.rag_service import generate_answer

def ask_ai(query):
    retrieved_products = retrieve_products(query)
    print(f"Retrieved {len(retrieved_products)} products for query: '{query}'")

    if not retrieved_products:
        return "No matching products found."

    response = generate_answer(
        user_query=query,
        products=retrieved_products
    )

    return response