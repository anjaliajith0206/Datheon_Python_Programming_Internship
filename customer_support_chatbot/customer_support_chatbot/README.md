# Rule-Based Customer Support Chatbot

## Description
A terminal-based customer support chatbot built with Python. It uses regular
expressions and predefined FAQ responses to identify user intents.

## Requirements
- Python 3.8 or newer
- No third-party packages required (`re` is part of Python's standard library)

## Run in VS Code
1. Extract this ZIP file.
2. Open the `customer_support_chatbot` folder in VS Code.
3. Open the integrated terminal.
4. Run:

```bash
python chatbot.py
```

On some macOS/Linux systems, use `python3 chatbot.py`.

## Supported topics
- Greetings
- Business hours
- Products
- Prices
- Delivery and shipping
- Payment methods
- Returns, refunds, and exchanges
- Contact information
- Multiple intents in one message
- Unknown-query fallback
- Exit commands: `bye`, `exit`, `quit`

## Customize
Edit `FAQ_DATA` in `chatbot.py` to add or change supported keywords and responses.
Replace the sample business details with accurate information before using the bot.

## Example
```text
You: Hi
Bot: Hello! Welcome to Customer Support. How can I help you today?

You: Tell me about delivery and payment
Bot: Our standard delivery usually takes 3-5 business days.
We accept UPI, debit cards, credit cards, and cash on delivery.

You: bye
Bot: Thank you for contacting us!
Bot: Have a great day. Goodbye!
```
