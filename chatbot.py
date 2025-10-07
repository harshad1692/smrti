import os
from openai import OpenAI
from dotenv import load_dotenv

# Load .env if available
load_dotenv()

# Get API key
api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    api_key = input("Enter your OpenAI API key: ").strip()

# Initialize OpenAI client
client = OpenAI(api_key=api_key)
def chat_with_gpt(messages):
    """Send conversation history to GPT and get a reply"""
    response = client.chat.completions.create(
        model="gpt-5-nano",  # or "gpt-4o", "gpt-4o-8k"
        messages=messages,
        store=True
        )
    return response.choices[0].message.content.strip()

if __name__ == "__main__":
    print("🤖 Chatbot CLI (type 'exit' to quit)\n")
    
    # Start conversation with a system role
    conversation = [
        {"role": "system", "content": "You are a helpful assistant."}
        ]
        
    while True:
        user_input = input("\n you: ")
        if user_input.lower() in ["exit", "quit", "bye"]:
            print("chatbot: Goodbye! 👋")
            break
            
        # Add user input
        conversation.append({"role": "user", "content": user_input})

        # Get GPT response
        response = chat_with_gpt(conversation)
        print("chatbot:", response)

        # Add GPT response
        conversation.append({"role": "assistant", "content": response})
