# ==========================================================
# Retrieval Service
# Retrieves relevant documents from ChromaDB
# ==========================================================
 
import os
 
from dotenv import load_dotenv
from dotenv import load_dotenv
load_dotenv()  # Load environment variables from .env file
from langchain_chroma import Chroma
 
from langchain_openai import AzureOpenAIEmbeddings

embeddings = AzureOpenAIEmbeddings(
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
    api_version=os.getenv("AZURE_OPENAI_API_VERSION"),
    azure_deployment=os.getenv("AZURE_OPENAI_EMBEDDING_DEPLOYMENT"),
)

 
# ==========================================================
# Vector Database Path
# ==========================================================
 
BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)
 
VECTOR_DB_PATH = os.path.join(
    BASE_DIR,
    "vector_db"
)
 
# ==========================================================
# Load Chroma Vector Database
# ==========================================================
 
vector_db = Chroma(
    persist_directory=VECTOR_DB_PATH,
    embedding_function=embeddings
)

print("✅ Chroma Vector Database loaded successfully.")
 
# ==========================================================
# Retrieve Documents
# ==========================================================
 
def retrieve_products_by_query(query, k=5):
    """
    Retrieves the most relevant documents
    from the Chroma Vector Database.
 
    Parameters
    ----------
    query : str
        User question.
 
    k : int
        Number of documents to retrieve.
 
    Returns
    -------
    list
        List of LangChain Document objects.
    """
 
    try:
 
        results = vector_db.similarity_search_with_relevance_scores(
            query=query,
            k=k
        )
        print("=" * 50)
        print("QUERY:", query)
        print("Retrieved Docs:", len(results))

        for i, (doc, score) in enumerate(results):
            print(f"\nDocument {i+1} (Score: {score})")
            print(doc.page_content[:300])
 
        documents = []
 
        for doc, score in results:
 
            # Ignore poor matches
           # if score >= 0.60:
                documents.append(doc)
 
        return documents
 
    except Exception as e:
 
        print("Retrieval Error :", e)
        return []