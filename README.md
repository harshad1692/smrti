# smrti
A simple command-line chatbot built with OpenAI’s GPT models (gpt-5-nano, gpt-4o, gpt-4o-8k). Users can interact with the bot in a terminal. The chatbot supports conversation memory and allows secure handling of the OpenAI API key.

Features
    Interactive CLI chatbot experience.
    Conversation memory (previous messages are remembered).
    Supports multiple GPT models.
    Secure API key handling via environment variable or .env file.

Requirements
    Python 3.10 or above
    OpenAI account & API key

Install dependencies:
    pip install -r requirements.txt

Setup
1. Using Environment Variable (Recommended)
Set your API key in your system environment:
Mac/Linux:
export OPENAI_API_KEY="your_api_key_here"
Windows (CMD):
set OPENAI_API_KEY="your_api_key_here"
Then run the chatbot:
python chatbot.py

2. Using a .env File
Create a file named .env in the project folder:
OPENAI_API_KEY=your_api_key_here
The chatbot will automatically read the API key using python-dotenv.

3. Runtime Input
If the environment variable or .env is not set, the chatbot will prompt:
Enter your OpenAI API key: 

Usage
    python chatbot.py
    Example interaction:
    🤖 Chatbot CLI (type 'exit' to quit)

    you: Hello!
    chatbot: Hi there! How can I help you today?

    you: Tell me a joke
    chatbot: Why did the computer go to the doctor? Because it caught a virus! 😄

    you: exit
    chatbot: Goodbye! 👋
