from google import genai
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Create Gemini client
client = genai.Client()

print("Gemini Chatbot (type 'exit' to quit)\n")

while True:
    # Ask user for input
    user_question = input("You: ")

    if user_question.lower() in ["exit", "quit"]:
        print("Bot: Goodbye!")
        break

    # Send question to Gemini
    response = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=user_question
    )

    # Print answer
    print("Bot:", response.text)