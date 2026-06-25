import os
from google import genai
api_key="YOUR_GEMINI_API_KEY"
client = genai.Client(api_key=api_key)
history=[]
print("Gemini chatbot with memory")
print("type 'exit' to quit.\n")
while True:
    user_input=input("You: ")
    if user_input.lower()=="exit":
        print("Bye! Hope to see you again")
        break
    history.append(f"user: {user_input}")
    conversation="\n".join(history)
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=conversation
    )
    bot_reply = response.text
    print(f"Bot: {bot_reply}\n")
    history.append(f"Bot: {bot_reply}")