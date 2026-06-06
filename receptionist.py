from stt import listen
from tts import speak
from memory import add_message, get_history, clear_history
from storage import save_to_google_doc
from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

SYSTEM_PROMPT = """You are a professional AI receptionist.
Your job is to:
- Greet the customer politely
- Ask their name and purpose of call
- Answer their questions helpfully
- Book appointments if needed
- End the call politely
Keep responses short and professional."""

add_message("system", SYSTEM_PROMPT)

def run_receptionist():
    print("📞 AI Receptionist Started!")
    speak("Thank you for calling! How can I assist you today?")

    while True:
        user_input=listen()
        print("Customer said:", user_input)

        if any(word in user_input.lower() for word in ["bye","goodbye","thank you","exit"]):
            speak("Thank you for calling. Have a great day!")
            save_to_google_doc(get_history())
            clear_history()
            break
        add_message("user", user_input)
        response = client.chat.completions.create(
             model="llama-3.3-70b-versatile",
             messages=get_history()
              
          )
        ai_reply = response.choices[0].message.content
        add_message("assistant",ai_reply)
        speak(ai_reply)

        
run_receptionist()
