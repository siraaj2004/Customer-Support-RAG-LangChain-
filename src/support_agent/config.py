import os
from pathlib import Path

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

ROOT = Path(__file__).resolve().parents[2]
if not (ROOT / "data").exists() and (Path.cwd() / "data").exists():
    ROOT = Path.cwd()
APP_NAME = "Customer Support Agent"
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY", "")
MODEL_NAME = os.getenv("OPENROUTER_MODEL", "openai/gpt-4o-mini")
CHROMA_PATH = os.getenv("CHROMA_PATH", str(ROOT / "storage" / "chroma_db"))
CHROMA_COLLECTION = os.getenv("CHROMA_COLLECTION", "customer-support-info")
RETRIEVAL_K = int(os.getenv("RETRIEVAL_K", "3"))
KNOWLEDGE_BASE_DIR = ROOT / "data" / "knowledge_base"
