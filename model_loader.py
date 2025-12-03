# model_loader.py
from transformers import pipeline

MODEL_NAME = "microsoft/phi-3-mini-4k-instruct"   # e.g. "meta-llama/Llama-3-8B-Instruct"

print(f"⏳ Loading model: {MODEL_NAME} ...")
pipe = pipeline(
    "text-generation",
    model=MODEL_NAME,
    device_map="auto",
    dtype="auto"
)
print("✅ Model loaded successfully.")

def generate_reply(prompt):
    """Generate text using the shared model."""
    result = pipe(prompt, max_new_tokens=350, temperature=0.7, do_sample=True)[0]["generated_text"]
    return result
