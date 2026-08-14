import os
import speech_recognition as sr
from groq import Groq

# --- CONFIGURATION ---
# Replace with your key from https://console.groq.com/keys
GROQ_API_KEY = "xxxxxxxxxxxxxx"

client = Groq(api_key=GROQ_API_KEY)
recognizer = sr.Recognizer()

def listen():
    with sr.Microphone() as source:
        print("\n[LISTENING...] (Speak now)")
        recognizer.adjust_for_ambient_noise(source, duration=1)
        try:
            audio = recognizer.listen(source, timeout=5)
            text = recognizer.recognize_google(audio) # Free, no key needed
            print(f"YOU: {text}")
            return text
        except:
            return None

def get_ai_response(user_text):
    print("[THINKING...] (Groq is ultra-fast)")
    # Using Llama 3.3 70B - one of the fastest/smartest models in 2026
    chat_completion = client.chat.completions.create(
        messages=[{"role": "user", "content": user_text}],
        model="llama-3.3-70b-versatile",
    )
    return chat_completion.choices[0].message.content

def speak(text):
    print(f"AI: {text}")
    # Mac built-in 'say' command - instant and offline
    clean_text = text.replace("'", "").replace('"', "")
    os.system(f"say '{clean_text}'")

if __name__ == "__main__":
    print("Fast AI Assistant Active. Say 'Exit' to stop.")
    while True:
        user_voice_text = listen()
        if user_voice_text:
            if "exit" in user_voice_text.lower():
                break
            
            response = get_ai_response(user_voice_text)
            speak(response)
