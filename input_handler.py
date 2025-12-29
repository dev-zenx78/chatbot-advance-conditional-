# input_handler.py

import speech_recognition as sr
import time
from output_handler import speak_output  # So AI can speak during fallback

def get_user_input():
    recognizer = sr.Recognizer()

    try:
        with sr.Microphone() as source:
            print("🎙️ Listening (say something)...")
            speak_output("I'm listening.")
            audio = recognizer.listen(source)

        text = recognizer.recognize_google(audio)
        print(f"🗣️ You said: {text}")
        return text

    except sr.UnknownValueError:
        print("❌ Didn't catch that.")
        speak_output("I didn't catch that. Please type your message instead.")

    except sr.RequestError:
        print("⚠️ Speech service error.")
        speak_output("Speech service is down. Please type your message instead.")

    # 💬 Fallback to keyboard
    text = input("⌨️ Type your message: ")
    return text





if __name__ == "__main__":
    user_input = get_user_input()
    print(f"User input: {user_input}")
    # Here you can add further processing of the user input