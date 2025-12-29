# skills.py

import datetime
from output_handler import speak_output
from calculator import calculate_expression  # Import calculator skill

def process_input(user_input):
    user_input = user_input.lower()

    if "hello" in user_input or "hi" in user_input:
        speak_output("Hello! How can I help you today?")

    elif "time" in user_input:
        now = datetime.datetime.now().strftime("%I:%M %p")
        speak_output(f"The current time is {now}")

    elif "bye" in user_input or "goodbye" in user_input:
        speak_output("Goodbye! Have a great day.")
        return False  # This will signal to exit the main loop

    elif "weather" in user_input:
        speak_output("I can't check the weather right now, but I can help with other things.")

    elif "joke" in user_input:
        import pyjokes
        joke = pyjokes.get_joke()
        speak_output(joke)

    elif "news" in user_input:
        speak_output("I can't check the news right now, but I can help with other things.")    

    elif "sports" in user_input:
        speak_output("I can't check the sports news right now, but I can help with other things.")

    elif any(op in user_input for op in ["+", "-", "*", "/", "plus", "minus", "times", "divided by"]):
        result = calculate_expression(user_input)
        speak_output(result)
    elif "what" in user_input and "can" in user_input and "do" in user_input:
        speak_output("i can tell you a joke and have a conversation with you")
    else:
        speak_output("I'm not sure how to respond to that yet.")

    return True  # Continue running
