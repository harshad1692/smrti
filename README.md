# smrti
A beautiful WhatsApp-like chat UI powered by a local LLM (HuggingFace Transformers) and a FastAPI backend.

This project lets you chat with any LLM locally using a frontend that looks and feels like WhatsApp.

🚀 Features
✅ WhatsApp-style UI

Chat bubbles (green + white)

Message timestamps

Rounded input field

Floating send button

WhatsApp wallpaper inside chat window

Mobile-friendly layout

✅ Local LLM Integration

Uses HuggingFace Transformers

Loads models like Phi-3, Llama, Mistral, Gemma, etc.

Fully offline — no API keys required

✅ FastAPI Backend

Clean REST API (POST /chat)

Serves UI + static assets

Shared model instance for performance

✅ CLI Chatbot Included

Chat via terminal with streaming typing effect.

🗂 Project Structure
chatbot/
│
├── app.py                 # FastAPI backend
├── model_loader.py        # Loads the HuggingFace LLM once
├── cli_chat.py            # Optional CLI chatbot
│
└── static/
      ├── index.html       # WhatsApp-style frontend
      ├── style.css        # UI styling + wallpaper support
      ├── script.js        # Frontend logic
      └── wallpaper.png    # WhatsApp-style background

🧰 Requirements

Install dependencies:

pip install fastapi uvicorn transformers accelerate colorama


⚙️ Setup Instructions
1️⃣ Clone project
git clone <your_repo>
cd smrti

2️⃣ Add WhatsApp wallpaper

Save wallpaper.png inside:

static/wallpaper.png

3️⃣ Set your model

Edit model_loader.py:

MODEL_NAME = "microsoft/phi-3-mini-4k-instruct"


You can use any model from HuggingFace.

▶️ Run the Backend
python app.py


You should see:

Model loaded successfully.
Uvicorn running at http://0.0.0.0:8000


Now open:

👉 http://localhost:8000

Your WhatsApp-style chat UI is ready!

💬 Chat Using CLI (Optional)
python cli_chat.py


This also uses the same model.

🧠 How It Works
Frontend

Sends conversation history to /chat

Renders WhatsApp-style bubbles

Auto-scrolls

Displays timestamps

Backend

Builds a prompt from messages

Sends to model using .generate()

Cleans hallucinated prefixes

Returns only the assistant response

Model

Loaded once → shared across requests → fast inference.

🖼 Screenshots

(Add your own here)

[ WhatsApp-style UI Home ]
[ Chat view example ]
[ CLI Chatbot example ]

🛠 Customization
Change wallpaper

Replace:

static/wallpaper.png


Use any image:

background: url('/static/wallpaper.png') repeat;
