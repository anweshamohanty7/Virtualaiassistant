"""content.py - Quotes, jokes and facts.

Each feature keeps a predefined list of strings and uses the random
module to pick one. Choosing content by a simple rule is a very small
cousin of a recommendation engine.
"""

import random

QUOTES = [
    "Every expert was once a beginner who refused to quit.",
    "Small steps every day beat big plans that never start.",
    "Mistakes are just your program telling you what to fix next.",
    "Progress, not perfection, is what gets you there.",
    "You don't have to be great to start, but you have to start to be great.",
    "Debug your doubts the same way you debug your code: one line at a time.",
    "Consistency turns ordinary effort into extraordinary results.",
    "The best time to learn something new was yesterday; the next best is now.",
    "Hard things feel impossible only until they feel familiar.",
    "Keep going. Today's confusion is tomorrow's understanding.",
]

JOKES = [
    "Why did the developer go broke? Because they used up all their cache.",
    "Why do Python programmers wear glasses? Because they can't C.",
    "How many programmers does it take to change a light bulb? None, that's a hardware problem.",
    "Why was the computer cold? It left its Windows open.",
    "I would tell you a UDP joke, but you might not get it.",
    "Why did the function break up with the loop? It felt like they were going in circles.",
    "A SQL query walks into a bar, sees two tables and asks: 'Can I join you?'",
    "Why do programmers prefer dark mode? Because light attracts bugs.",
    "What's a computer's favourite snack? Microchips.",
    "There are 10 kinds of people: those who understand binary and those who don't.",
]

FACTS = [
    "Honey never spoils; edible honey has been found in ancient Egyptian tombs.",
    "Octopuses have three hearts and blue blood.",
    "The Python language is named after the comedy group Monty Python, not the snake.",
    "The first computer 'bug' was a real moth found in a Harvard computer in 1947.",
    "A day on Venus is longer than a year on Venus.",
    "Bananas are botanically berries, but strawberries are not.",
    "Ada Lovelace wrote what is often called the first computer program in the 1840s.",
    "The perceptron, the ancestor of modern neural networks, was invented by Frank Rosenblatt in 1958.",
    "Sharks have existed for longer than trees have.",
    "Wombats produce cube-shaped droppings.",
]


def get_random_quote():
    """Return one random motivational quote."""
    return random.choice(QUOTES)


def get_random_joke():
    """Return one random joke."""
    return random.choice(JOKES)


def get_random_fact():
    """Return one random fact."""
    return random.choice(FACTS)
