import os
from transformers import pipeline

# --------------------------
# Load Model
# --------------------------

# Replace with your model name (e.g., "gpt2", "meta-llama/Llama-3-8B-Instruct", etc.)
MODEL_NAME = "microsoft/phi-3-mini-4k-instruct"

print(f"Loading model: {MODEL_NAME} ...")
pipe = pipeline(
    "text-generation",
    model=MODEL_NAME,
    device_map="auto",
    dtype="auto"
)
print("Model loaded successfully.\n")


# --------------------------
# Chat Function
# --------------------------

def chat_with_model(messages):
    """
    Builds a conversation-style prompt and sends it to the model.
    Returns only the assistant response.
    """

    # Build prompt from entire conversation
    prompt = ""
    for msg in messages:
        role = msg["role"].upper()
        content = msg["content"]
        prompt += f"{role}: {content}\n"
    
    # Tell model to continue as assistant
    prompt += "ASSISTANT:"

    # Generate text
    output = pipe(prompt, max_new_tokens=300, do_sample=True, temperature=0.7)[0]["generated_text"]

    # Extract only assistant reply
    reply = output.split("ASSISTANT:")[-1].strip()

    # Remove accidental future "USER:" or "SYSTEM:" hallucinations
    for token in ["USER:", "SYSTEM:", "ASSISTANT:"]:
        if token in reply:
            reply = reply.split(token)[0].strip()

    return reply


# --------------------------
# CLI Chat Loop
# --------------------------

if __name__ == "__main__":
    print("🤖 Local LLM Chatbot CLI (type 'exit' to quit)\n")
    
    # Initial system instruction
    conversation = [
        {"role": "system", "content": "You are a helpful assistant."}
    ]

    while True:
        user_input = input("\nyou: ")

        if user_input.lower() in ["exit", "quit", "bye"]:
            print("assistant: Goodbye! 👋")
            break

        # Add user message
        conversation.append({"role": "user", "content": user_input})

        # Get model response
        reply = chat_with_model(conversation)

        print("assistant:", reply)

        # Save assistant reply
        conversation.append({"role": "assistant", "content": reply})
