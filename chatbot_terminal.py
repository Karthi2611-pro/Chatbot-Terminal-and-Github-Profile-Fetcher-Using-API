import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

MODEL = "gemini-3.8-flash"
chat = client.chats.create(model=MODEL)

print("Type 'Quit' to exit the chat.")

while True:
    text = input("You: ")
    if text.strip().lower() in ["quit", "exit"]:
        print("Exiting the chat.")
        break
    try:
        reply = chat.send_message(text)
        print("AI:",reply.text)
    except Exception as e:
        print(f"An error occurred: {e}")
