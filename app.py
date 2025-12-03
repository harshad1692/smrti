from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from model_loader import generate_reply
import uvicorn

app = FastAPI()

# Serve static folder
app.mount("/static", StaticFiles(directory="static"), name="static")

class ChatRequest(BaseModel):
    conversation: list

def build_prompt(conversation):
    text = ""
    for msg in conversation:
        text += f"{msg['role'].upper()}: {msg['content']}\n"
    return text + "ASSISTANT:"

def clean_reply(text):
    reply = text.split("ASSISTANT:")[-1].strip()
    for token in ["USER:", "SYSTEM:", "ASSISTANT:"]:
        if token in reply:
            reply = reply.split(token)[0].strip()
    return reply

@app.post("/chat")
async def chat_api(req: ChatRequest):
    prompt = build_prompt(req.conversation)
    full = generate_reply(prompt)
    return {"reply": clean_reply(full)}

@app.get("/", response_class=HTMLResponse)
async def serve_ui():
    with open("static/index.html", "r") as f:
        return f.read()
    
if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
