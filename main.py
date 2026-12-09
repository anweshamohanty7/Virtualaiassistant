"""main.py - Entry point for Mini Alexa, the Virtual AI Assistant.

The program is a rule-based assistant. Every loop iteration does:

    input -> normalize -> keyword match (intent) -> call a module -> print

AI concepts shown here: rule-based system, intent recognition, keyword
detection and pattern matching.
"""

import ai_concepts
import calculator
import content
import datetime_utils
import game
import greetings
import help_menu

BORDER = "=" * 43
TITLE = "MINI ALEXA - VIRTUAL ASSISTANT".center(43)

# Intent table: the first row whose keywords appear in the input wins.
# (Order matters: it is part of the rule set.)
INTENT_KEYWORDS = [
    ("exit", {"exit", "quit", "bye", "goodbye"}),
    ("help", {"help", "commands", "menu"}),
    ("calculate", {"calculate", "calc", "compute", "math"}),
    ("game", {"game", "guess", "play"}),
    ("time", {"time"}),
    ("date", {"date"}),
    ("joke", {"joke", "funny", "laugh"}),
    ("quote", {"quote", "motivate", "motivation", "motivational", "inspire"}),
    ("fact", {"fact", "trivia"}),
    ("recommend", {"recommend", "recommendation", "suggest", "activity"}),
    ("perceptron", {"perceptron", "neuron"}),
    ("greeting", {"hi", "hello", "hey", "hola", "namaste", "morning", "evening"}),
]

FALLBACK_MESSAGE = "I'm not sure I understood that — type 'help' to see what I can do."


def say(text):
    """Print text as the assistant, indenting extra lines under the first."""
    lines = text.split("\n")
    print("Assistant: " + lines[0])
    for line in lines[1:]:
        print("           " + line)


def normalize(text):
    """Lowercase the input and strip surrounding spaces."""
    return text.lower().strip()


def extract_words(text):
    """Split normalized text into a set of words with punctuation removed."""
    return {word.strip(".,?!'\"") for word in text.split()}


def find_intent(text):
    """Pattern matching: decide which feature the (normalized) text asks for."""
    words = extract_words(text)
    for intent, keywords in INTENT_KEYWORDS:
        if words & keywords:
            return intent
        # A bare calculation like "12 + 8" needs no keyword.
        if intent == "calculate" and calculator.looks_like_expression(text):
            return intent
    return "fallback"


# --- respond_* functions: one per intent (single responsibility each) ------
def respond_greeting(session):
    say(greetings.respond_hello(session["name"]))


def respond_time():
    say(datetime_utils.get_current_time())


def respond_date():
    say(datetime_utils.get_current_date())


def respond_calculator(text):
    # "calculate" on its own: ask what to calculate.
    if text.strip() in ("calculate", "calc", "compute", "math"):
        say("What would you like to calculate? (for example: 12 + 8)")
        text = normalize(input("You: "))
    say(calculator.respond_calculation(text))


def respond_quote(session):
    say(f"Here's something for you, {session['name']}:\n\"{content.get_random_quote()}\"")


def respond_joke(session):
    say(f"Here's one for you, {session['name']}:\n{content.get_random_joke()}")


def respond_fact(session):
    say(f"Did you know, {session['name']}?\n{content.get_random_fact()}")


def respond_game(session):
    game.play_guessing_game(session["name"])


def respond_recommend():
    say(ai_concepts.recommend_activity(datetime_utils.get_current_hour()))


def respond_perceptron():
    ai_concepts.perceptron_demo()


def respond_help():
    help_menu.print_help()


def respond_fallback():
    say(FALLBACK_MESSAGE)


def end_session(session):
    """Print the goodbye message (and one 'learned preference' remark)."""
    name = session["name"]
    favourite = ai_concepts.most_used_feature(session["usage"])
    message = f"Goodbye, {name}! Have a great day."
    if favourite:
        message += f"\n(I noticed you used '{favourite}' the most this session.)"
    say(message)


def handle_command(raw_text, session):
    """Route one line of user input. Returns False when the session should end."""
    text = normalize(raw_text)
    if not text:
        say("Type a command, or 'help' to see what I can do.")
        return True

    intent = find_intent(text)

    if intent == "exit":
        return False

    # Remember which features the user likes (a tiny "learning" demo).
    if intent not in ("fallback", "greeting", "help"):
        session["usage"][intent] = session["usage"].get(intent, 0) + 1

    # The rule set: explicit if/elif branches, one per intent.
    if intent == "greeting":
        respond_greeting(session)
    elif intent == "time":
        respond_time()
    elif intent == "date":
        respond_date()
    elif intent == "calculate":
        respond_calculator(text)
    elif intent == "quote":
        respond_quote(session)
    elif intent == "joke":
        respond_joke(session)
    elif intent == "fact":
        respond_fact(session)
    elif intent == "game":
        respond_game(session)
    elif intent == "recommend":
        respond_recommend()
    elif intent == "perceptron":
        respond_perceptron()
    elif intent == "help":
        respond_help()
    else:
        respond_fallback()
    return True


def main():
    """Run the assistant until the user exits."""
    session = {"name": "friend", "usage": {}}  # in-memory state only

    print(BORDER)
    print(TITLE)
    print(BORDER)

    try:
        session["name"] = greetings.get_user_name()
        say(greetings.build_greeting(session["name"]))

        running = True
        while running:
            try:
                running = handle_command(input("\nYou: "), session)
            except (EOFError, KeyboardInterrupt):
                raise  # handled below as a graceful exit
            except Exception:  # last-resort safety net so the loop never crashes
                say("Oops, something went wrong on my side. Let's try that again.")
    except (EOFError, KeyboardInterrupt):
        print()  # Ctrl+C / Ctrl+D: finish the line, then say goodbye

    end_session(session)
    print(BORDER)


if __name__ == "__main__":
    main()
