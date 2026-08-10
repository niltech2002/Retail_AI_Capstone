# ==========================================================
# Recommendation Service
# Reads Product Catalog
# Applies Filters
# Uses TF-IDF Recommendation Engine
# ==========================================================
 
import pandas as pd
 
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from services.rag_service import generate_recommendation
 
# ==========================================================
# Load Product Catalog
# ==========================================================
 
try:
 
    products = pd.read_csv(
        "data/product_catalog_300_products.csv"
    )
 
    print("✅ Product Catalog Loaded")
 
except Exception as e:
 
    print("❌ Unable to load Product Catalog")
 
    print(e)
 
    products = pd.DataFrame()
 
# ==========================================================
# Prepare Recommendation Engine
# ==========================================================
 
if not products.empty:
 
    products["combined_text"] = (
 
        products["Product_Name"].fillna("")
        + " "
        + products["Category"].fillna("")
        + " "
        + products["Brand"].fillna("")
        + " "
        + products["Description"].fillna("")
 
    )
 
    vectorizer = TfidfVectorizer(
        stop_words="english"
    )
 
    tfidf_matrix = vectorizer.fit_transform(
        products["combined_text"]
    )

 # ==========================================================
# Recommendation Function
# ==========================================================
 
def recommend_products(
    product="",
    category="All",
    rating=0,
    price="All Prices"
):
 
    """
    Returns the most relevant products
    from the CSV.
    """
 
    if products.empty:
 
        return pd.DataFrame()
 
    filtered = products.copy()
 
    # ----------------------------------------
    # Category Filter
    # ----------------------------------------
 
    if category != "All":
 
        filtered = filtered[
            filtered["Category"]
            .str.lower()
            ==
            category.lower()
        ]
 
    # ----------------------------------------
    # Rating Filter
    # ----------------------------------------
 
    filtered = filtered[
        filtered["Rating"] >= float(rating)
    ]
 
    # ----------------------------------------
    # Price Filter
     
    min_price = price[0]
    max_price = price[1]
 
    filtered = filtered[
    (filtered["Price"] >= min_price) &
    (filtered["Price"] <= max_price)
    ]
 
    # ----------------------------------------
    # Availability Filter
    # ----------------------------------------
 
    filtered = filtered[
        filtered["Availability"]
        .str.contains(
            "In Stock|Limited",
            case=False,
            na=False
        )
    ]
 
    # ----------------------------------------
    # Product Search
    # ----------------------------------------
 
    if product.strip() != "":
 
        query_vector = vectorizer.transform(
            [product]
        )
 
        similarity = cosine_similarity(
            query_vector,
            tfidf_matrix
        ).flatten()
 
        filtered = filtered.copy()
 
        filtered["Similarity"] = similarity[
            filtered.index
        ]
 
        filtered = filtered.sort_values(
            by="Similarity",
            ascending=False
        )
 
    # ----------------------------------------
    # Return Top Products
    # ----------------------------------------

    top_products = filtered.head(5)
    query=f"""
    Product: {product}
    Category: {category}
    Rating: {rating}
    Price: {price}
    """

    return generate_recommendation(query, top_products)

# ==========================================
# Retrieve One Product by Name
# ==========================================
 
def get_product_by_name(product_name):
 
    if products.empty:
        return None
 
    result = products[
        products["Product_Name"]
        .str.lower()
        .str.contains(product_name.lower(), na=False)
    ]
 
    if result.empty:
        return None
 
    return result.iloc[0]