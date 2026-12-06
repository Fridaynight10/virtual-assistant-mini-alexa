"""
help_menu.py
Displays all supported commands clearly on startup and whenever 'help' is typed.
"""

def print_help():
    """Prints the formatted list of supported commands and descriptions."""
    menu = (
        "\nHere is what I can do:\n"
        "  - time        : Show the current system time\n"
        "  - date        : Show today's date\n"
        "  - calculate   : Solve math (e.g., 'calculate 12 + 8' or '25 * 4')\n"
        "  - quote       : Get a random motivational quote\n"
        "  - joke        : Hear a random programming/general joke\n"
        "  - fact        : Learn a random fun fact\n"
        "  - game        : Play a number-guessing game (5 tries)\n"
        "  - recommend   : AI Demo — Rule-based activity suggestion by time of day\n"
        "  - perceptron  : DL Demo — Run a single-neuron (Perceptron) calculation\n"
        "  - help        : Show this command menu again\n"
        "  - exit        : Quit the assistant\n"
    )
    print(menu)
