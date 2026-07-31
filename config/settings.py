import os
from pathlib import Path
from dotenv import load_dotenv
 
# ==================== Load Environment Variables ====================
 
load_dotenv(override=True)
 
# ==================== Project Paths ====================
 
BASE_DIR = Path(__file__).resolve().parent.parent
 
DATA_DIR = BASE_DIR / "data"
ASSETS_DIR = BASE_DIR / "assets"
VECTOR_DB_DIR = BASE_DIR / "vector_db"
 
# ==================== API Configuration ====================
 
API_KEY = os.getenv("ANTHROPIC_API_KEY")
BASE_URL = os.getenv("LLM_ENDPOINT")
MODEL_NAME = os.getenv("LLM_MODEL")
 
# ==================== LLM Configuration ====================
 
TEMPERATURE = 0.2
MAX_TOKENS = 2048
STREAMING = False
 
# ==================== RAG Configuration ====================
 
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200
TOP_K = 5