"""calculator.py - Arithmetic parsing and calculation logic.

AI concept: Pattern matching. The assistant has to pull two numbers and
an operator out of free-form text such as "calculate 12 + 8" or
"what is 6 times 7".
"""

import re

# Words people might type instead of symbols.
WORD_OPERATORS = {
    " plus ": " + ",
    " minus ": " - ",
    " times ": " * ",
    " multiplied by ": " * ",
    " divided by ": " / ",
}

# Words that may appear in front of the expression and should be ignored.
LEADING_PHRASES = ("calculate", "calc", "compute", "solve", "what is", "what's", "whats")

# number  operator  number   (numbers may be negative or decimal)
EXPRESSION_PATTERN = re.compile(
    r"^\s*(-?\d+(?:\.\d+)?)\s*([+\-*/x])\s*(-?\d+(?:\.\d+)?)\s*$"
)


def parse_expression(text):
    """Turn text into (number1, operator, number2), or None if it can't be read."""
    cleaned = " " + text.lower().strip().rstrip("?=") + " "
    for word, symbol in WORD_OPERATORS.items():
        cleaned = cleaned.replace(word, symbol)
    cleaned = cleaned.strip()

    for phrase in LEADING_PHRASES:
        if cleaned.startswith(phrase):
            cleaned = cleaned[len(phrase):].strip()
            break

    match = EXPRESSION_PATTERN.match(cleaned)
    if match is None:
        return None
    first, operator, second = match.groups()
    return float(first), operator, float(second)


def looks_like_expression(text):
    """True when the text is a plain calculation such as '12 + 8'."""
    return parse_expression(text) is not None


def calculate(first, operator, second):
    """Apply the operator to the two numbers.

    Raises ZeroDivisionError when dividing by zero (handled by the caller).
    """
    if operator == "+":
        return first + second
    if operator == "-":
        return first - second
    if operator in ("*", "x"):
        return first * second
    if operator == "/":
        return first / second
    raise ValueError(f"Unsupported operator: {operator}")


def format_number(value):
    """Show whole numbers without a trailing .0 and trim float noise."""
    value = round(value, 10)
    if value == int(value):
        return str(int(value))
    return str(value)


def respond_calculation(text):
    """Return the assistant's reply for a calculation request (never raises)."""
    parsed = parse_expression(text)
    if parsed is None:
        return "I couldn't read that calculation. Try something like: calculate 12 + 8"
    first, operator, second = parsed
    try:
        result = calculate(first, operator, second)
    except ZeroDivisionError:
        return "I can't divide by zero — try a different number."
    return f"The result is {format_number(result)}"
