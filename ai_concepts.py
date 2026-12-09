"""ai_concepts.py - Conceptual AI / ML / DL demonstrations.

Nothing here is trained. Each function uses plain Python so you can see
the *idea* behind a concept before meeting real libraries later.

  * recommend_activity()  -> rule-based decision making (a hand-written
                             "decision tree"; also a stand-in for a classifier)
  * perceptron()          -> one artificial neuron
  * perceptron_demo()     -> forward propagation, plus an optional hidden layer
  * most_used_feature()   -> "learning" a preference from the session
"""


# ---------------------------------------------------------------------------
# AI concept: rule-based decision making / simple decision tree
# ---------------------------------------------------------------------------
def recommend_activity(hour):
    """Recommend an activity for the given hour (0-23).

    The if / elif chain below is a tiny decision tree: the input feature
    (the hour) is tested against ranges and each branch leads to one
    labelled output category, just like a classifier assigns a label.
    """
    if 5 <= hour < 8:
        label, advice = "morning routine", "stretch a little and have a healthy breakfast."
    elif 8 <= hour < 12:
        label, advice = "focus time", "this is a great time for your hardest study or coding task."
    elif 12 <= hour < 14:
        label, advice = "lunch", "take a proper lunch break and step away from the screen."
    elif 14 <= hour < 17:
        label, advice = "steady work", "keep going on your project, and take a short walk if you feel sleepy."
    elif 17 <= hour < 20:
        label, advice = "exercise or hobby", "go for a walk, play a sport or enjoy a hobby."
    elif 20 <= hour < 22:
        label, advice = "wind down", "have dinner, review what you learned and plan tomorrow."
    else:
        label, advice = "rest", "it's late, so get some sleep and recharge for tomorrow."

    return f"It's around {hour:02d}:00, so my rule says: {advice}\n(Predicted category: '{label}')"


# ---------------------------------------------------------------------------
# DL concept: artificial neuron / perceptron
# ---------------------------------------------------------------------------
def step_activation(value):
    """Step activation function: output 1 if the value is above 0, else 0."""
    return 1 if value > 0 else 0


def perceptron(inputs, weights, bias):
    """One artificial neuron.

    weighted sum = (input1 * weight1) + (input2 * weight2) + ...
    output       = step_activation(weighted sum + bias)

    Returns (weighted_sum, total_with_bias, output).
    """
    weighted_sum = sum(x * w for x, w in zip(inputs, weights))
    total = weighted_sum + bias
    return weighted_sum, total, step_activation(total)


def ask_number(prompt, low=0, high=10):
    """Ask for a number between low and high, repeating until it is valid."""
    while True:
        raw = input(prompt).strip()
        try:
            value = float(raw)
        except ValueError:
            print(f"Assistant: Please enter a number between {low} and {high}.")
            continue
        if low <= value <= high:
            return value
        print(f"Assistant: Please stay between {low} and {high}.")


def perceptron_demo():
    """Walk through one neuron answering "Should I go for a walk?".

    The weights and bias are FIXED by hand. A real network would *learn*
    them from data; here we only show how the calculation flows
    (forward propagation): inputs -> weights/bias -> activation -> output.
    """
    weights = [0.5, 0.3, 0.2]
    bias = -5

    print("Assistant: Let's ask one artificial neuron: 'Should I go for a walk now?'")
    print("           Rate each factor from 0 (low) to 10 (high).")
    weather = ask_number("  Weather (10 = perfect): ")
    free_time = ask_number("  Free time (10 = plenty): ")
    energy = ask_number("  Energy (10 = full of beans): ")
    inputs = [weather, free_time, energy]

    weighted_sum, total, output = perceptron(inputs, weights, bias)
    terms = " + ".join(f"{x:g}*{w}" for x, w in zip(inputs, weights))

    print()
    print(f"  Inputs:             {[round(x, 2) for x in inputs]}")
    print(f"  Weights (fixed):    {weights}")
    print(f"  Weighted sum:       {terms} = {round(weighted_sum, 2)}")
    print(f"  {'Add bias (' + str(bias) + '):':<20}{round(weighted_sum, 2)} + ({bias}) = {round(total, 2)}")
    print(f"  Step activation:    {round(total, 2)} > 0 ? -> output {output}")
    print(f"  Decision:           {'Yes, go for a walk!' if output else 'Maybe not right now.'}")

    # Optional hidden layer: two small neurons feed a final neuron.
    print()
    print("Assistant: Bonus - a tiny network with a hidden layer:")
    _, _, hidden_1 = perceptron([weather, free_time], [0.6, 0.4], -5)   # "nice outside & time?"
    _, _, hidden_2 = perceptron([energy, free_time], [0.7, 0.3], -5)    # "energy & time?"
    _, _, final = perceptron([hidden_1, hidden_2], [1, 1], -1.5)         # both must say yes
    print(f"  Hidden neuron 1 (weather + free time): {hidden_1}")
    print(f"  Hidden neuron 2 (energy + free time):  {hidden_2}")
    print(f"  Output neuron (needs both):            {final}")
    print(f"  Network says: {'Go for it!' if final else 'Not this time.'}")


# ---------------------------------------------------------------------------
# ML concept: "learning" a preference during the session
# ---------------------------------------------------------------------------
def most_used_feature(usage):
    """Return the feature the user asked for most often, or None.

    `usage` maps feature names to counts. Remembering what the user does
    and reusing it mimics (very loosely) how a model keeps learned
    parameters.
    """
    if not usage:
        return None
    return max(usage, key=usage.get)
