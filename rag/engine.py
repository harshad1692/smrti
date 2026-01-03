import faiss, pickle, os
from sentence_transformers import SentenceTransformer

BASE = os.path.dirname(os.path.dirname(__file__))
INDEX = os.path.join(BASE, "rag/index.faiss")
STORE = os.path.join(BASE, "rag/store.pkl")

model = SentenceTransformer("all-MiniLM-L6-v2")

index = faiss.read_index(INDEX)
with open(STORE, "rb") as f:
    store = pickle.load(f)

def retrieve(query, k=5):
    vec = model.encode([query])
    distances, ids = index.search(vec, k)

    # relevance threshold
    if distances[0][0] > 0.7:
        return ""

    return "\n".join(store["chunks"][i] for i in ids[0])