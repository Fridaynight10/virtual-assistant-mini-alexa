"""
game.py
Demonstrates interactive loop control, state tracking, and exception handling.
"""
import random

def play_guessing_game(user_name):
    """Runs a 5-attempt number guessing game between 1 and 20."""
    secret_number = random.randint(1, 20)
    max_attempts = 5

    print(f"\nMini Alexa: I'm thinking of a number between 1 and 20, {user_name}. You have {max_attempts} tries!")

    for attempt in range(1, max_attempts + 1):
        try:
            guess_text = input(f"  Attempt {attempt}/{max_attempts} - Guess a number: ").strip()
            guess = int(guess_text)
        except ValueError:
            print("  Invalid input! Please enter a whole number between 1 and 20.")
            continue

        if guess == secret_number:
            return f"Congratulations, {user_name}! You guessed {secret_number} in {attempt} attempt(s)!"
        elif guess < secret_number:
            print("  Hint: Go HIGHER!")
        else:
            print("  Hint: Go LOWER!")

    return f"Out of tries, {user_name}! The number I was thinking of was {secret_number}."
