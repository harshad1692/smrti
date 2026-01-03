import os, faiss, pickle
from sentence_transformers import SentenceTransformer
from pypdf import PdfReader
import docx

BASE = os.path.dirname(os.path.dirname(__file__))
DATA = os.path.join(BASE, "data")
INDEX = os.path.join(BASE, "rag/index.faiss")
STORE = os.path.join(BASE, "rag/store.pkl")

model = SentenceTransformer("all-MiniLM-L6-v2")

def read_file(path):
    if path.endswith(".pdf"):
        return "\n".join(p.extract_text() or "" for p in PdfReader(path).pages)
    if path.endswith(".docx"):
        d = docx.Document(path)
        return "\n".join(p.text for p in d.paragraphs)
    return open(path, "r", encoding="utf-8", errors="ignore").read()

def ingest_single_file(path):
    text = read_file(path)
    chunks = [text[i:i+500] for i in range(0, len(text), 500)]
    emb = model.encode(chunks)

    if os.path.exists(INDEX):
        index = faiss.read_index(INDEX)
        with open(STORE, "rb") as f:
            store = pickle.load(f)
        if "sources" not in store:
            store["sources"] = []
    else:
        index = faiss.IndexFlatL2(emb.shape[1])
        store = {"chunks": [], "sources": []}

    index.add(emb)
    store["chunks"].extend(chunks)
    store["sources"].extend([os.path.basename(path)] * len(chunks))

    faiss.write_index(index, INDEX)
    with open(STORE, "wb") as f:
        pickle.dump(store, f)

if __name__ == "__main__":
    for f in os.listdir(DATA):
        ingest_single_file(os.path.join(DATA, f))
    print("✅ RAG index built")
