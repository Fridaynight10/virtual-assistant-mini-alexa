"""
main.py
Virtual AI Assistant (Mini Alexa) — Nexbridge Technologies AI Internship Project 1
Demonstrates Human-Computer Interaction (HCI) loop, text normalization,
keyword/intent recognition, and modular routing.
"""
from greetings import get_user_name, build_greeting
from help_menu import print_help
from datetime_utils import get_current_time, get_current_date
from calculator import calculate
from content import get_random_quote, get_random_joke, get_random_fact
from game import play_guessing_game
from ai_concepts import recommend_activity, perceptron_demo

def route_command(user_input, user_name):
    """Normalizes input and matches keywords to the appropriate feature module."""
    text = user_input.lower().strip()

    # FR-11: Exit commands
    if text in ["exit", "quit", "bye", "goodbye"]:
        return "EXIT"

    # Conversational greeting check
    if text in ["hi", "hello", "hey"]:
        return f"Hello again, {user_name}! What would you like to do?"

    # FR-10: Help menu
    if "help" in text or "what can you do" in text:
        print_help()
        return None

    # FR-03 & FR-04: Date and Time
    if "time" in text:
        return get_current_time(user_name)
    if "date" in text or "day" in text:
        return get_current_date(user_name)

    # FR-05: Calculator (matches 'calculate' keyword or arithmetic operators)
    if "calculate" in text or "calc" in text or any(op in text for op in ['+', '-', '*', '/']):
        return calculate(text, user_name)

    # FR-06, FR-07, FR-08: Entertainment & Facts
    if "quote" in text or "motivat" in text:
        return get_random_quote()
    if "joke" in text or "laugh" in text:
        return get_random_joke()
    if "fact" in text:
        return get_random_fact()

    # FR-09: Number Guessing Game
    if "game" in text or "guess" in text:
        return play_guessing_game(user_name)

    # FR-13: Rule-Based Activity Recommendation
    if "recommend" in text or "activity" in text or "suggest" in text:
        return recommend_activity(user_name)

    # FR-14: Perceptron Demo
    if "perceptron" in text or "neuron" in text or "dl" in text:
        return perceptron_demo(user_name)

    # FR-12: Friendly Fallback
    return f"I'm not sure I understood that, {user_name} — type 'help' to see what I can do."

def main():
    print("=" * 55)
    print("         MINI ALEXA - VIRTUAL AI ASSISTANT")
    print("=" * 55)

    # FR-01 & FR-02: Capture and store user's name
    user_name = get_user_name()
    print(f"\nMini Alexa: {build_greeting(user_name)}")

    # Show everything the assistant can do immediately on startup
    print_help()

    # Main HCI command loop
    while True:
        try:
            user_input = input("You: ").strip()
            if not user_input:
                continue

            response = route_command(user_input, user_name)

            if response == "EXIT":
                print(f"\nMini Alexa: Goodbye, {user_name}! Have a great day.")
                print("=" * 55)
                break

            if response:
                print(f"Mini Alexa: {response}\n")

        except KeyboardInterrupt:
            print(f"\n\nMini Alexa: Session interrupted. Goodbye, {user_name}!")
            break

if __name__ == "__main__":
    main()
