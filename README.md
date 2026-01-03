SMRTI is a local LLM-powered chatbot with a WhatsApp-like UI and enterprise-grade RAG (Retrieval Augmented Generation).

It allows you to:

Chat normally with an LLM

Upload documents and query them using RAG

Automatically fall back to LLM when documents are not relevant

Clearly see whether a response came from LLM or RAG

Built with FastAPI + HuggingFace Transformers + FAISS.

✨ Key Features
💬 Chat Experience

WhatsApp-style chat bubbles

Message timestamps

✓ sent / ✓✓ delivered ticks

Auto-scroll to latest message

Dark mode toggle

📎 Document Support

Upload documents from UI using 📎 pin icon

Supported formats:

.txt

.md

.pdf

.docx

Documents are auto-indexed for RAG

🧠 Smart RAG (Hallucination-Safe)

RAG ON / OFF toggle

Strong semantic match only (high precision)

If document is not relevant → automatic fallback to LLM

No forced RAG answers

Clear response source label:

Source: RAG

Source: LLM

🎯 Accuracy Controls

RAG responses → low temperature (0.2) for factual accuracy

LLM chat → higher temperature (0.7) for better reasoning & fluency

Long responses supported (up to 1024 tokens)

🗂 Project Structure
smrti/
│
├── app.py                 # FastAPI backend
├── model_loader.py        # LLM loader with dynamic temperature
├── requirement.txt
│
├── rag/
│   ├── ingest.py          # Document ingestion & indexing
│   └── engine.py          # Vector search + strong match logic
│
├── data/                  # Uploaded documents
│
└── static/
    ├── index.html         # WhatsApp-style UI
    ├── script.js          # Frontend logic
    ├── style.css          # Light/Dark theme + chat styling
    └── wallpaper.png      # Chat background

⚙️ Requirements

Python 3.9+

macOS / Linux / Windows

(Optional) Apple Silicon GPU (MPS supported)

📦 Installation
1️⃣ Clone & enter project
cd smrti

2️⃣ Create virtual environment (recommended)
python3 -m venv venv
source venv/bin/activate

3️⃣ Install dependencies
pip install -r requirement.txt

📚 Using RAG (Document Q&A)
1️⃣ Add documents

Upload files directly from UI 📎

Or place files manually in:

data/

2️⃣ Build RAG index (required once or after doc changes)
python rag/ingest.py


This creates:

rag/index.faiss
rag/store.pkl

▶️ Run the Application
python app.py


Server starts at:

http://localhost:8000


Open in browser:
👉 http://localhost:8000