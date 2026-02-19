from brain.intent_parser import parse_intent
from core.router import handle_intent

print("Nova Core Initialized.")

while True:
    user_input = input("Nova > ")
    intent = parse_intent(user_input)
    handle_intent(intent, raw_input=user_input)

