from transformers import pipeline

MODEL_NAME = "microsoft/phi-3-mini-4k-instruct"

pipe = pipeline(
    "text-generation",
    model=MODEL_NAME,
    device_map="auto",
    dtype="auto"
)

def generate_reply(prompt, temperature=0.2):
    return pipe(
        prompt,
        max_new_tokens=1024,
        do_sample=True,
        temperature=temperature
    )[0]["generated_text"]
