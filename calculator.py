def calculate_expression(text):
    # Convert words to symbols
    text = text.lower()
    text = text.replace("plus", "+")
    text = text.replace("minus", "-")
    text = text.replace("times", "*")
    text = text.replace("multiplied by", "*")
    text = text.replace("x", "*")
    text = text.replace("divided by", "/")
    text = text.replace("divide by", "/")
    text = text.replace("mod", "%")
    text = text.replace("modulo", "%")

    try:
        result = eval(text)
        return f"The answer is {result}"
    except Exception as e:
        return f"Sorry, I couldn't calculate that. Error: {e}"

