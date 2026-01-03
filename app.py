from fastapi import FastAPI, UploadFile, File
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from model_loader import generate_reply
from rag.engine import retrieve
from rag.ingest import ingest_single_file
import uvicorn, os, shutil

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")

DATA_DIR = "data"
os.makedirs(DATA_DIR, exist_ok=True)

class ChatRequest(BaseModel):
    conversation: list
    rag_enabled: bool = False

def build_prompt(conversation, rag_enabled):
    user_query = conversation[-1]["content"]

    context = retrieve(user_query) if rag_enabled else ""

    if rag_enabled and context.strip():
        header = f"""
You are a technical assistant.

RULES:
- Answer ONLY from the context.
- Do NOT add extra information.

Context:
{context}
"""
        source = "RAG"
    else:
        header = "You are a helpful assistant.\n"
        source = "LLM"

    prompt = header + "\nConversation:\n"
    for msg in conversation:
        prompt += f"{msg['role'].upper()}: {msg['content']}\n"
    prompt += "ASSISTANT:"

    return prompt, source


def clean_reply(text):
    reply = text.split("ASSISTANT:")[-1].strip()
    for t in ["USER:", "SYSTEM:", "ASSISTANT:"]:
        if t in reply:
            reply = reply.split(t)[0].strip()
    return reply

@app.post("/chat")
async def chat(req: ChatRequest):
    prompt, source = build_prompt(req.conversation, req.rag_enabled)
    temperature = 0.7 if source == "LLM" else 0.2

    out = generate_reply(prompt, temperature=temperature)

    return {
        "reply": clean_reply(out),
        "source": source
    }

@app.post("/upload")
async def upload(file: UploadFile = File(...)):
    path = os.path.join(DATA_DIR, file.filename)
    with open(path, "wb") as f:
        shutil.copyfileobj(file.file, f)
    ingest_single_file(path)
    return {"status": "uploaded"}

@app.get("/", response_class=HTMLResponse)
async def ui():
    return open("static/index.html").read()

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
