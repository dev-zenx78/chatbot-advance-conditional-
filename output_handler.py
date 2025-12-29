# output_handler.py

import asyncio
import edge_tts
import random
import string
import os
from playsound import playsound

def generate_filename():
    return ''.join(random.choices(string.ascii_lowercase, k=8)) + ".mp3"

async def speak(text):
    filename = generate_filename()
    communicate = edge_tts.Communicate(text, voice="en-US-JennyNeural")

  # You can change the voice here
    await communicate.save(filename)
    playsound(filename)
    os.remove(filename)

def speak_output(text):
    print("AI:", text)
    asyncio.run(speak(text))


