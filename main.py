# main.py

from input_handler import get_user_input
from skills import process_input

def main():
    speak_output = lambda msg: print("🧠 Error: output_handler not loaded.")  # Just in case

    try:
        from output_handler import speak_output  # Import inside so it loads with everything ready
    except ImportError:
        print("⚠️ Couldn't import output_handler.")

    speak_output("Hey! I'm your AI assistant. How can I help you today?")

    running = True
    while running:
        user_input = get_user_input()
        running = process_input(user_input)



if __name__ == "__main__":
    main()







def calculate_expression(text):
    # Convert words to symbols (optional)
    text = text.lower()
    text = text.replace("plus", "+").replace("minus", "-")
    text = text.replace("times", "*").replace("multiplied by", "*")
    text = text.replace("divided by", "/")

    try:
        result = eval(text)
        return f"The answer is {result}"
    except:
        return "Sorry, I couldn't calculate that."
