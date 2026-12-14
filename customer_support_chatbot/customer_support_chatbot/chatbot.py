import re

# Rule-Based Customer Support Chatbot

FAQ_DATA = {
    "business_hours": {
        "patterns": [
            r"\b(business hours|working hours|opening time|closing time|office hours)\b",
            r"\b(when.*open|when.*close)\b"
        ],
        "response": "Our business hours are Monday to Saturday, 9:00 AM to 6:00 PM."
    },
    "products": {
        "patterns": [
            r"\b(products|product list|catalogue|catalog)\b",
            r"\b(what.*sell|available products)\b"
        ],
        "response": "We offer electronics, accessories, home appliances, and other products."
    },
    "price": {
        "patterns": [r"\b(price|cost|pricing|how much)\b"],
        "response": "Product prices vary depending on the item. Please provide the product name."
    },
    "delivery": {
        "patterns": [r"\b(delivery|shipping|shipment|deliver)\b"],
        "response": "Our standard delivery usually takes 3-5 business days."
    },
    "payment": {
        "patterns": [r"\b(payment|pay|upi|cash|card|payment methods)\b"],
        "response": "We accept UPI, debit cards, credit cards, and cash on delivery."
    },
    "return": {
        "patterns": [r"\b(return|refund|exchange|replace)\b"],
        "response": "Products can be returned within 7 days of delivery, subject to our return policy."
    },
    "contact": {
        "patterns": [r"\b(contact|phone number|email|support|customer care)\b"],
        "response": "You can contact our customer support team at support@example.com."
    }
}


def normalize_input(user_input):
    """Normalize whitespace and convert input to lowercase."""
    return re.sub(r"\s+", " ", user_input.lower().strip())


def identify_intents(user_input):
    """Return every intent that matches the user's message."""
    matched_intents = []

    for intent, details in FAQ_DATA.items():
        if any(re.search(pattern, user_input) for pattern in details["patterns"]):
            matched_intents.append(intent)

    return matched_intents


def get_response(user_input):
    """Generate a response for greeting, FAQ intents, or unknown queries."""
    if re.search(
        r"\b(hi|hello|hey|good morning|good afternoon|good evening)\b",
        user_input
    ):
        return "Hello! Welcome to Customer Support. How can I help you today?"

    intents = identify_intents(user_input)

    if intents:
        return "\n".join(FAQ_DATA[intent]["response"] for intent in intents)

    return (
        "Sorry, I couldn't understand your question.\n"
        "Please ask about business hours, products, prices, delivery, "
        "payment, returns, or contact information."
    )


def chatbot():
    print("=" * 50)
    print("       WELCOME TO CUSTOMER SUPPORT CHATBOT")
    print("=" * 50)
    print("Bot: Hello! How can I assist you today?")
    print("Bot: Type 'bye', 'exit', or 'quit' to end the chat.")

    while True:
        try:
            user_input = input("\nYou: ")

            if not user_input.strip():
                print("Bot: Please enter a valid message.")
                continue

            message = normalize_input(user_input)

            if re.fullmatch(r"(bye|exit|quit)", message):
                print("Bot: Thank you for contacting us!")
                print("Bot: Have a great day. Goodbye!")
                break

            print("Bot:", get_response(message))

        except KeyboardInterrupt:
            print("\nBot: Chat ended. Goodbye!")
            break
        except (EOFError, OSError) as error:
            print(f"\nBot: Input ended. Goodbye! ({error})")
            break
        except Exception as error:
            print("Bot: Something went wrong. Please try again.")
            print("Error:", error)


if __name__ == "__main__":
    chatbot()
