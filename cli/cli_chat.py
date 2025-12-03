import os
import sys
import time
from transformers import pipeline
from colorama import Fore, Style, init

# Initialize color support for Windows/Linux
init(autoreset=True)

# --------------------------
# Load Model
# --------------------------

MODEL_NAME = "microsoft/phi-3-mini-4k-instruct"   # Example: "meta-llama/Llama-3-8B-Instruct"

print(Fore.YELLOW + f"⏳ Loading model: {MODEL_NAME} ...")
pipe = pipeline(
    "text-generation",
    model=MODEL_NAME,
    device_map="auto",
    dtype="auto"
)
print(Fore.GREEN + "✅ Model loaded successfully.\n")


# --------------------------
# Typing Effect (Streaming)
# --------------------------

def stream_print(text, delay=0.015):
    """Simulates typing effect"""
    for ch in text:
        sys.stdout.write(ch)
        sys.stdout.flush()
        time.sleep(delay)
    print()


# --------------------------
# Chat Function
# --------------------------

MAX_HISTORY_CHARS = 6000  # Auto-truncate long chat

def chat_with_model(messages):
    """
    Builds conversation prompt, sends to model, extracts assistant reply.
    """

    # Convert conversation to readable format
    prompt = ""
    for msg in messages:
        prompt += f"{msg['role'].upper()}: {msg['content']}\n"

    # Signal assistant to continue
    prompt += "ASSISTANT:"

    # Ensure history does not grow too large
    if len(prompt) > MAX_HISTORY_CHARS:
        prompt = prompt[-MAX_HISTORY_CHARS:]

    # Generate output
    result = pipe(
        prompt,
        max_new_tokens=400,
        do_sample=True,
        temperature=0.7,
        eos_token_id=None
    )[0]["generated_text"]

    # Extract content after last "ASSISTANT:"
    reply = result.split("ASSISTANT:")[-1].strip()

    # Clean hallucinated roles
    for token in ["USER:", "SYSTEM:", "ASSISTANT:"]:
        if token in reply:
            reply = reply.split(token)[0].strip()

    return reply


# --------------------------
# CLI Chat Loop
# --------------------------

if __name__ == "__main__":
    print(Fore.CYAN + "🤖 Local LLM Chatbot CLI (type 'exit' to quit)\n")

    conversation = [
        {"role": "system", "content": "You are a helpful assistant."}
    ]

    while True:
        user_input = input(Fore.BLUE + "\nyou: " + Style.RESET_ALL)

        if user_input.lower() in ["exit", "quit", "bye"]:
            print(Fore.MAGENTA + "assistant: Goodbye! 👋")
            break

        # Add user message
        conversation.append({"role": "user", "content": user_input})

        # Get model's reply
        reply = chat_with_model(conversation)

        print(Fore.GREEN + "assistant: ", end="")
        stream_print(reply)  # Streaming effect

        # Add assistant message
        conversation.append({"role": "assistant", "content": reply})
