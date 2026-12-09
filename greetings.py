"""greetings.py - Greeting logic and name capture.

AI concept: Human-Computer Interaction. The assistant starts the
conversation, collects the user's name, and stores it so later
responses can be personalised.
"""

import random

# Phrases people commonly type before their name ("my name is Priya").
NAME_PREFIXES = ("my name is ", "i am ", "i'm ", "im ", "call me ", "it's ", "this is ")
MAX_NAME_LENGTH = 30


def clean_name(raw_name):
    """Tidy up what the user typed so it can be used as a name.

    Removes lead-in phrases such as "my name is", trims spaces and
    capitalises names typed fully in lowercase.
    """
    name = raw_name.strip()
    lowered = name.lower()
    for prefix in NAME_PREFIXES:
        if lowered.startswith(prefix):
            name = name[len(prefix):].strip()
            break
    name = name[:MAX_NAME_LENGTH].strip()
    if name.islower():
        name = name.title()
    return name


def get_user_name():
    """Greet the user, ask for their name and keep asking until we get one."""
    print("Assistant: Hi! I'm Mini Alexa. What's your name?")
    while True:
        name = clean_name(input("You: "))
        if name:
            return name
        print("Assistant: I didn't catch that. What should I call you?")


def build_greeting(name):
    """Return the short welcome shown right after the name is captured."""
    return f"Nice to meet you, {name}! Type 'help' to see what I can do."


def respond_hello(name):
    """Return a random friendly reply when the user says hello (rule: greeting intent)."""
    replies = [
        f"Hello, {name}! How can I help?",
        f"Hey {name}! Nice to hear from you. Type 'help' to see my commands.",
        f"Hi {name}! What would you like to do?",
    ]
    return random.choice(replies)
