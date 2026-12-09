"""help_menu.py - Formats and prints the help text."""

# (command, description) pairs, kept in one list so the menu is easy to extend.
COMMANDS = [
    ("time", "show current time"),
    ("date", "show current date"),
    ("calculate", "do a calculation (e.g. calculate 12 + 8)"),
    ("joke", "tell a joke"),
    ("quote", "motivational quote"),
    ("fact", "random fact"),
    ("game", "play number guessing game"),
    ("recommend", "AI demo: rule-based activity suggestion"),
    ("perceptron", "DL demo: a single artificial neuron"),
    ("help", "show this menu"),
    ("exit", "quit the assistant"),
]


def print_help():
    """Print every supported command with a one-line description."""
    print("Assistant:")
    for command, description in COMMANDS:
        print(f"  - {command:<12}{description}")
