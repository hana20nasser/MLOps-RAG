import chromadb
from chromadb.utils import embedding_functions
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

client = chromadb.PersistentClient(
    path=str(BASE_DIR / "db_simple")
)

ef = embedding_functions.SentenceTransformerEmbeddingFunction(
    model_name="all-MiniLM-L6-v2"
)

collection = client.get_or_create_collection(
    name="policy", embedding_function=ef
)

with open(BASE_DIR / "docs" / "company_policy.txt", "r", encoding="utf-8") as f:
    documents = [
        line for line in f.read().split("\n")
        if line.strip()
    ]

ids = [f"id_{i}" for i in range(len(documents))]

collection.add(documents=documents, ids=ids)

print("Simple ingestion complete!")
