"""game.py - Number guessing game.

Uses random.randint() to pick a secret number. The player has a limited
number of attempts and gets 'higher' / 'lower' hints.
"""

import random

MIN_NUMBER = 1
MAX_NUMBER = 20
MAX_ATTEMPTS = 5
QUIT_WORDS = {"quit", "exit", "stop", "give up", "q"}


def play_guessing_game(name, secret=None):
    """Run one round of the game and return "won", "lost" or "quit".

    `secret` can be supplied for testing; otherwise a random number is used.
    Invalid input (text, out-of-range numbers) does not use up an attempt.
    """
    if secret is None:
        secret = random.randint(MIN_NUMBER, MAX_NUMBER)

    print(f"Assistant: I'm thinking of a number between {MIN_NUMBER} and {MAX_NUMBER}. "
          f"You have {MAX_ATTEMPTS} tries.")
    print("           (Type 'quit' any time to stop playing.)")

    attempts_used = 0
    while attempts_used < MAX_ATTEMPTS:
        raw_guess = input("Guess a number: ").strip().lower()

        if raw_guess in QUIT_WORDS:
            print(f"Assistant: No problem, {name}. The number was {secret}.")
            return "quit"

        try:
            guess = int(raw_guess)
        except ValueError:
            print("Assistant: Please enter a whole number (for example 7).")
            continue

        if guess < MIN_NUMBER or guess > MAX_NUMBER:
            print(f"Assistant: Stay between {MIN_NUMBER} and {MAX_NUMBER}, please.")
            continue

        attempts_used += 1
        if guess == secret:
            print(f"Assistant: You got it, {name}! It took you {attempts_used} "
                  f"{'try' if attempts_used == 1 else 'tries'}.")
            return "won"

        remaining = MAX_ATTEMPTS - attempts_used
        hint = "higher" if guess < secret else "lower"
        if remaining > 0:
            print(f"Assistant: Not quite. Go {hint}! {remaining} "
                  f"{'try' if remaining == 1 else 'tries'} left.")

    print(f"Assistant: Out of tries! The number was {secret}. Better luck next time, {name}.")
    return "lost"
