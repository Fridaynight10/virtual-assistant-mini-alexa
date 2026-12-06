"""
calculator.py
Demonstrates AI Concepts:
- Pattern Matching: Uses regular expressions to extract numbers and operators
  from natural user text.
- Error Handling: Prevents crashes on division by zero or invalid inputs.
"""
import re

def parse_expression(user_input):
    """Extracts (num1, operator, num2) from user text, or returns None."""
    match = re.search(r'(-?\d+(?:\.\d+)?)\s*([\+\-\*\/])\s*(-?\d+(?:\.\d+)?)', user_input)
    if not match:
        return None
    num1 = float(match.group(1))
    operator = match.group(2)
    num2 = float(match.group(3))
    return num1, operator, num2

def calculate(user_input, user_name):
    """Performs basic arithmetic (+, -, *, /) safely."""
    parsed = parse_expression(user_input)
    if not parsed:
        return f"Please provide two numbers and an operator (+, -, *, /), {user_name}. Example: 'calculate 12 + 8'."

    num1, op, num2 = parsed

    if op == '+':
        result = num1 + num2
    elif op == '-':
        result = num1 - num2
    elif op == '*':
        result = num1 * num2
    elif op == '/':
        if num2 == 0:
            return f"I can't divide by zero, {user_name} — try a different number."
        result = num1 / num2

    # Format whole numbers cleanly (e.g., 20.0 -> 20)
    formatted_result = int(result) if result.is_integer() else round(result, 4)
    return f"The result is {formatted_result}, {user_name}."
