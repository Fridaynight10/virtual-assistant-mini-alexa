"""
greetings.py
Demonstrates AI/ML Concepts:
- Session State / Memory: Capturing and reusing the user's name simulates how
  an intelligent system retains context during an interaction.
"""

def get_user_name():
    """Prompts the user for their name on startup and ensures it is not empty."""
    while True:
        name = input("Mini Alexa: Hi! I'm Mini Alexa. What's your name? ").strip()
        if name:
            return name
        print("Mini Alexa: Please enter a name so I know what to call you!")

def build_greeting(user_name):
    """Returns a personalized greeting using the stored session name."""
    return f"Nice to meet you, {user_name}!"
