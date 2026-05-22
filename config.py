# config.py
from dotenv import load_dotenv
import os

load_dotenv()

GROQ_API_KEY    = os.getenv("GROQ_API_KEY")
TAVILY_API_KEY  = os.getenv("TAVILY_API_KEY")

# Updated Groq models (2025)
SUPERVISOR_MODEL = "llama-3.3-70b-versatile"   # smartest — for routing
WORKER_MODEL     = "llama-3.1-8b-instant"       # fast — for agent work
CRITIC_MODEL     = "llama-3.3-70b-versatile"    # balanced — for quality check

# Graph limits
MAX_ITERATIONS    = 10
QUALITY_THRESHOLD = 0.80

# RAG config
CHUNK_SIZE    = 800
CHUNK_OVERLAP = 100
TOP_K_RESULTS = 4