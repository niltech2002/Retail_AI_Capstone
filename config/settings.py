import os
from dotenv import load_dotenv
 
# ==========================================================
# Load Environment Variables
# ==========================================================
 
load_dotenv()
 
# ==========================================================
# Azure OpenAI Configuration
# ==========================================================
 
AZURE_OPENAI_API_KEY = os.getenv("AZURE_OPENAI_API_KEY")
AZURE_OPENAI_ENDPOINT = os.getenv("AZURE_OPENAI_ENDPOINT")
AZURE_OPENAI_DEPLOYMENT = os.getenv("AZURE_OPENAI_DEPLOYMENT")
AZURE_OPENAI_API_VERSION = os.getenv("AZURE_OPENAI_API_VERSION")
AZURE_OPENAI_EMBEDDING_DEPLOYMENT = os.getenv(
    "AZURE_OPENAI_EMBEDDING_DEPLOYMENT"
)
 
# ==========================================================
# Model Parameters
# ==========================================================
 
TEMPERATURE = float(os.getenv("TEMPERATURE", 0.3))
MAX_TOKENS = int(os.getenv("MAX_TOKENS", 1024))
STREAMING = os.getenv("STREAMING", "True").lower() == "true"