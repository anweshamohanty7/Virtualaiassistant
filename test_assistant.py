"""Automated checks that mirror the PRD testing checklist.

Run with:  python -m unittest -v
"""

import unittest
from datetime import datetime
from unittest.mock import patch

import ai_concepts
import calculator
import content
import datetime_utils
import game
import greetings
import main


class CalculatorTests(unittest.TestCase):
    def test_four_operators(self):
        self.assertEqual(calculator.respond_calculation("calculate 12 + 8"), "The result is 20")
        self.assertEqual(calculator.respond_calculation("calculate 12 - 8"), "The result is 4")
        self.assertEqual(calculator.respond_calculation("calculate 12 * 8"), "The result is 96")
        self.assertEqual(calculator.respond_calculation("calculate 12 / 8"), "The result is 1.5")

    def test_words_and_bare_expressions(self):
        self.assertEqual(calculator.respond_calculation("what is 6 times 7"), "The result is 42")
        self.assertEqual(calculator.respond_calculation("9 divided by 3"), "The result is 3")

    def test_divide_by_zero(self):
        self.assertIn("divide by zero", calculator.respond_calculation("calculate 5 / 0"))

    def test_non_numeric(self):
        self.assertIn("couldn't read", calculator.respond_calculation("calculate abc + 2"))

    def test_float_noise(self):
        self.assertEqual(calculator.respond_calculation("0.1 + 0.2"), "The result is 0.3")


class RoutingTests(unittest.TestCase):
    def test_intents(self):
        cases = {
            "what time is it?": "time", "date": "date", "tell me a joke": "joke",
            "quote": "quote", "random fact please": "fact", "let's play a game": "game",
            "help": "help", "bye": "exit", "hello": "greeting", "12+8": "calculate",
            "recommend something": "recommend", "perceptron": "perceptron", "asdkfj": "fallback",
        }
        for text, expected in cases.items():
            with self.subTest(text=text):
                self.assertEqual(main.find_intent(main.normalize(text)), expected)

    def test_fallback_does_not_stop_loop(self):
        session = {"name": "Priya", "usage": {}}
        with patch("builtins.print"):
            self.assertTrue(main.handle_command("asdkfj", session))
            self.assertTrue(main.handle_command("", session))

    def test_exit_stops_loop(self):
        self.assertFalse(main.handle_command("Exit", {"name": "Priya", "usage": {}}))


class ContentTests(unittest.TestCase):
    def test_random_variety(self):
        for getter in (content.get_random_quote, content.get_random_joke, content.get_random_fact):
            self.assertGreaterEqual(len({getter() for _ in range(40)}), 2)


class DateTimeTests(unittest.TestCase):
    def test_formats(self):
        moment = datetime(2026, 11, 19, 15, 45)
        self.assertEqual(datetime_utils.get_current_time(moment), "It's currently 3:45 PM.")
        self.assertEqual(datetime_utils.get_current_date(moment), "Today is Thursday, 19 November 2026.")


class GameTests(unittest.TestCase):
    def test_win_with_hints(self):
        with patch("builtins.input", side_effect=["3", "15", "10"]), patch("builtins.print"):
            self.assertEqual(game.play_guessing_game("Priya", secret=10), "won")

    def test_attempt_limit(self):
        with patch("builtins.input", side_effect=["1"] * 5), patch("builtins.print"):
            self.assertEqual(game.play_guessing_game("Priya", secret=10), "lost")

    def test_invalid_input_not_counted(self):
        guesses = ["abc", "99", "1", "1", "1", "1", "1"]
        with patch("builtins.input", side_effect=guesses), patch("builtins.print"):
            self.assertEqual(game.play_guessing_game("Priya", secret=10), "lost")


class AIConceptTests(unittest.TestCase):
    def test_recommendation_changes_with_time(self):
        self.assertNotEqual(ai_concepts.recommend_activity(9), ai_concepts.recommend_activity(23))

    def test_perceptron_outputs_binary(self):
        self.assertEqual(ai_concepts.perceptron([10, 10, 10], [0.5, 0.3, 0.2], -5)[2], 1)
        self.assertEqual(ai_concepts.perceptron([0, 0, 0], [0.5, 0.3, 0.2], -5)[2], 0)

    def test_most_used(self):
        self.assertEqual(ai_concepts.most_used_feature({"joke": 3, "fact": 1}), "joke")
        self.assertIsNone(ai_concepts.most_used_feature({}))


class GreetingTests(unittest.TestCase):
    def test_clean_name(self):
        self.assertEqual(greetings.clean_name("my name is priya"), "Priya")
        self.assertEqual(greetings.clean_name("  Alex  "), "Alex")


if __name__ == "__main__":
    unittest.main()
