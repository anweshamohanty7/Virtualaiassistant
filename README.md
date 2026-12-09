# Virtual AI Assistant (Mini Alexa)

Nexbridge Technologies AI Internship Program, Project 1 (`AI-INT-P1-VAA`).

A text-based, rule-based assistant that runs offline in the terminal using
only the Python standard library. It uses keyword detection and pattern
matching (no ML models, APIs, datasets or external packages).

## Requirements

- Python 3.8 or newer. Nothing else to install.

## Run it

```bash
cd virtual-ai-assistant
python main.py        # use python3 on macOS/Linux if needed
```

## Commands

| Type this    | What happens                                                  |
| ------------ | ------------------------------------------------------------- |
| `time`       | Shows the current time                                        |
| `date`       | Shows today's date                                            |
| `calculate`  | Arithmetic, e.g. `calculate 12 + 8`, `6 times 7`, or just `12+8` |
| `joke`       | Random joke                                                   |
| `quote`      | Random motivational quote                                     |
| `fact`       | Random fact                                                   |
| `game`       | Number guessing game (1-20, 5 tries, higher/lower hints)      |
| `recommend`  | AI demo: rule-based activity suggestion by time of day        |
| `perceptron` | DL demo: one artificial neuron plus a tiny hidden layer       |
| `help`       | Lists every command                                           |
| `exit`       | Quits (`quit` and `bye` also work)                            |

Unrecognised input gets a friendly fallback message; the program never crashes
on bad input (divide by zero, text instead of numbers, empty input, Ctrl+C/Ctrl+D).

## Project structure

```
virtual-ai-assistant/
|-- main.py             entry point, main loop, intent routing
|-- greetings.py        name capture and greetings
|-- datetime_utils.py   date and time
|-- calculator.py       expression parsing and arithmetic
|-- content.py          quotes, jokes, facts
|-- game.py             number guessing game
|-- ai_concepts.py      rule-based recommendation, perceptron, session "learning"
|-- help_menu.py        help text
|-- test_assistant.py   automated checks mirroring the PRD testing checklist
`-- README.md
```

## Where the AI / ML / DL concepts live

| Concept                         | Where to look                                              |
| ------------------------------- | ---------------------------------------------------------- |
| Rule-based system               | `handle_command()` in `main.py` (the if/elif rule set)     |
| Intent recognition / keywords   | `INTENT_KEYWORDS`, `find_intent()` in `main.py`            |
| Pattern matching                | `parse_expression()` in `calculator.py`, `extract_words()` |
| Decision tree / classification  | `recommend_activity()` in `ai_concepts.py`                 |
| Learning from the session       | `most_used_feature()` and the usage counter in `main.py`   |
| Neuron, weights, bias, step activation, forward propagation, hidden layer, perceptron | `perceptron()` and `perceptron_demo()` in `ai_concepts.py` |

Note: nothing is trained. Weights and bias in the perceptron demo are fixed by hand.

## Testing

Automated:

```bash
python -m unittest -v
```

Manual checklist (from the PRD): start the program, give a name and see it reused,
try `date`/`time`, all four calculator operators, divide by zero, non-numeric
calculation, repeat `joke`/`quote`/`fact` to see variety, play the game to win
and to lose, `help`, gibberish input, `recommend`, `perceptron`, then `exit`.

## Requirement coverage

FR-01 to FR-12 are covered by the core features above, FR-13 by `recommend`,
and FR-14 by `perceptron`.
