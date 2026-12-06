"""
ai_concepts.py
Demonstrates AI, ML, and DL Concepts:
1. Rule-Based Decision-Making & Decision Trees (ML Classification Analogy):
   recommend_activity() uses conditional branches on the current hour to classify
   the time of day into an activity category.
2. Artificial Neuron / Perceptron (DL Forward Propagation):
   perceptron_demo() takes numeric inputs, multiplies by fixed weights, adds a bias,
   and passes the weighted sum through a binary step activation function.
"""
import datetime

def recommend_activity(user_name):
    """FR-13: Rule-based recommendation based on the current hour of the day."""
    hour = datetime.datetime.now().hour

    if 5 <= hour < 12:
        period = "Morning"
        suggestion = "Have a healthy breakfast, review your daily tasks, and tackle your hardest coding problem."
    elif 12 <= hour < 17:
        period = "Afternoon"
        suggestion = "Take a short lunch break, hydrate, and test your Python modules."
    elif 17 <= hour < 21:
        period = "Evening"
        suggestion = "Wind down from heavy work, go for a walk, or review your project documentation."
    else:
        period = "Night"
        suggestion = "Avoid late-night screen fatigue and get some rest so you stay sharp tomorrow!"

    return (
        f"[AI Rule-Based Decision Demo]\n"
        f"  Detected Time Period: {period} (Hour: {hour}:00)\n"
        f"  Recommendation for {user_name}: {suggestion}"
    )

def perceptron_demo(user_name):
    """FR-14: Simplified single-neuron Perceptron with forward propagation."""
    print(f"\n[Deep Learning Concept: Single-Neuron Perceptron Demo]")
    print("Scenario: Decide whether to 'Study AI Today' (Output 1 = Yes, 0 = No)")
    print("Formula: Weighted Sum = (x1 * w1) + (x2 * w2) + bias")

    # Fixed weights and bias (no training library used)
    w1 = 0.6   # Weight for energy level
    w2 = 0.8   # Weight for free time
    bias = -5.0

    try:
        x1 = float(input("  Enter Input 1 - Your Energy Level (1 to 10): ").strip())
        x2 = float(input("  Enter Input 2 - Free Hours Available (0 to 5): ").strip())
    except ValueError:
        return f"Invalid numeric input, {user_name}. Please enter numbers next time!"

    # Forward propagation: weighted sum + bias
    weighted_sum = (x1 * w1) + (x2 * w2) + bias

    # Step activation function: outputs 1 if weighted_sum > 0, else 0
    output = 1 if weighted_sum > 0 else 0
    decision = "YES — Great time to study AI!" if output == 1 else "NO — Take a break first."

    return (
        f"\n  --- Forward Propagation Breakdown ---\n"
        f"  Inputs  : x1 = {x1}, x2 = {x2}\n"
        f"  Weights : w1 = {w1}, w2 = {w2} | Bias = {bias}\n"
        f"  Sum     : ({x1} * {w1}) + ({x2} * {w2}) + ({bias}) = {round(weighted_sum, 2)}\n"
        f"  Step Activation (Sum > 0 -> 1 else 0): {output}\n"
        f"  Neuron Output for {user_name}: {decision}"
    )
