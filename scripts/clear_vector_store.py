import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from support_agent.config import CHROMA_PATH


def main():
    path = Path(CHROMA_PATH)
    if not (path / "chroma.sqlite3").is_file():
        print(f"No Chroma DB found at {path}.")
        return
    from chromadb import PersistentClient
    client = PersistentClient(path=str(path))
    collections = client.list_collections()
    for collection in collections:
        client.delete_collection(collection.name)
    print(f"Cleared {len(collections)} Chroma collection(s) at {path}.")


if __name__ == "__main__":
    main()
