import os
from dotenv import load_dotenv
import pandas as pd
 
from langchain_chroma import Chroma
from langchain_openai import AzureOpenAIEmbeddings
from langchain_community.document_loaders import (
    PyPDFLoader,
    CSVLoader,
)
from langchain_text_splitters import RecursiveCharacterTextSplitter


load_dotenv()  # Load environment variables from .env file
AZURE_OPENAI_API_KEY = os.getenv("AZURE_OPENAI_API_KEY")
AZURE_OPENAI_ENDPOINT = os.getenv("AZURE_OPENAI_ENDPOINT")
AZURE_OPENAI_API_VERSION = os.getenv("AZURE_OPENAI_API_VERSION")
AZURE_OPENAI_EMBEDDING_DEPLOYMENT = os.getenv("AZURE_OPENAI_EMBEDDING_DEPLOYMENT")
 
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
 
DATA_DIR = os.path.join(BASE_DIR, "data")
 
VECTOR_DB_DIR = os.path.join(BASE_DIR, "vector_db")

vector_db = Chroma(
    persist_directory=VECTOR_DB_DIR,
    embedding_function=AzureOpenAIEmbeddings(
        api_key=AZURE_OPENAI_API_KEY,
        azure_endpoint=AZURE_OPENAI_ENDPOINT,
        api_version=AZURE_OPENAI_API_VERSION,
        azure_deployment=AZURE_OPENAI_EMBEDDING_DEPLOYMENT,
    ),
)

# ==========================================================
# Azure OpenAI Embeddings
# ==========================================================
 
embeddings = AzureOpenAIEmbeddings(
    api_key=AZURE_OPENAI_API_KEY,
    azure_endpoint=AZURE_OPENAI_ENDPOINT,
    api_version=AZURE_OPENAI_API_VERSION,
    azure_deployment=AZURE_OPENAI_EMBEDDING_DEPLOYMENT,
)
 
# ==========================================================
# Load PDFs
# ==========================================================
 
documents = []
 
pdf_files = [
    "Retail_Policies.pdf"
]
 
for pdf in pdf_files:
    path = os.path.join(DATA_DIR, pdf)
 
    if os.path.exists(path):
        loader = PyPDFLoader(path)
        documents.extend(loader.load())
        print(f"Loaded PDF: {pdf}")
    else:
        print(f"Skipped PDF: {pdf}")
 
# ==========================================================
# Load Product Catalog CSV
# ==========================================================
 
product_csv = os.path.join(DATA_DIR, "product_catalog_300_products.csv")
 
if os.path.exists(product_csv):
    loader = CSVLoader(file_path=product_csv)
    documents.extend(loader.load())
    print("Loaded Product Catalog")
 
# ==========================================================
# Load Customer Reviews CSV
# ==========================================================
 
review_csv = os.path.join(DATA_DIR, "customer_reviews_500.csv")
 
if os.path.exists(review_csv):
    loader = CSVLoader(file_path=review_csv)
    documents.extend(loader.load())
    print("Loaded Customer Reviews")

# ==========================================================
# Split Documents
# ==========================================================
 
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200,
)
 
chunks = text_splitter.split_documents(documents)
 
print(f"Total Documents Loaded : {len(documents)}")
print(f"Total Chunks Created   : {len(chunks)}")
 
# ==========================================================
# Delete Old Vector DB (if exists)
# ==========================================================
 
# if os.path.exists(VECTOR_DB_DIR):
#     import shutil
#     shutil.rmtree(VECTOR_DB_DIR)
#     print(f"Deleted old vector database at: {VECTOR_DB_DIR}")
 
# ==========================================================
# Create Chroma Vector Database
# ==========================================================
 
vector_db = Chroma.from_documents(
    documents=chunks,
    embedding=embeddings,
    persist_directory=VECTOR_DB_DIR,
)
 
print("=" * 60)
print("Vector Database Created Successfully!")
print(f"Saved at: {VECTOR_DB_DIR}")
print("=" * 60)
 
# ==========================================================
# Main
# ==========================================================
 
if __name__ == "__main__":
    print("Creating Azure Chroma Vector Database...")
    create_vector_db = vector_db