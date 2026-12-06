"""
content.py
Demonstrates ML Concepts:
- Recommendation Logic: Selecting an item from a curated pool mirrors how
  basic content recommendation engines serve varied outputs.
"""
import random

QUOTES = [
    "Code is like humor. When you have to explain it, it’s bad. – Cory House",
    "First, solve the problem. Then, write the code. – John Johnson",
    "Experience is the name everyone gives to their mistakes. – Oscar Wilde",
    "Simplicity is the soul of efficiency. – Austin Freeman",
    "Make it work, make it right, make it fast. – Kent Beck",
    "Every expert was once a beginner who refused to quit."
]

JOKES = [
    "Why did the developer go broke? Because they used up all their cache.",
    "Why do programmers prefer dark mode? Because light attracts bugs.",
    "How many programmers does it take to change a light bulb? None, that's a hardware problem.",
    "There are 10 types of people in the world: those who understand binary, and those who don't.",
    "A SQL query walks into a bar, walks up to two tables and asks: 'Can I join you?'",
    "Why was the computer cold? It left its Windows open."
]

FACTS = [
    "The first computer bug was an actual moth found stuck in a Harvard Mark II relay in 1947.",
    "Python was named after the comedy group Monty Python, not the snake.",
    "The first 1GB hard drive (1980) weighed over 500 pounds and cost $40,000.",
    "Over 90% of the world's currency exists only on computers, not as physical cash.",
    "The Apollo 11 guidance computer had less processing power than a modern USB-C charger.",
    "CAPTCHA stands for 'Completely Automated Public Turing test to tell Computers and Humans Apart'."
]

def get_random_quote():
    return f"Motivational Quote: \"{random.choice(QUOTES)}\""

def get_random_joke():
    return f"Joke: {random.choice(JOKES)}"

def get_random_fact():
    return f"Fun Fact: {random.choice(FACTS)}"
