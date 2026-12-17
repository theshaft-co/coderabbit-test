import unittest

from simple_utils import celsius_to_fahrenheit, count_words, reverse_string


class TestReverseString(unittest.TestCase):
    def test_reverses_characters(self):
        cases = (
            ("Python", "nohtyP"),
            ("", ""),
            ("x", "x"),
            ("aab", "baa"),
            ("ab cd!", "!dc ba"),
            ("é猫🙂", "🙂猫é"),
        )
        for original, expected in cases:
            with self.subTest(original=original):
                self.assertEqual(reverse_string(original), expected)


class TestCountWords(unittest.TestCase):
    def test_counts_whitespace_separated_words(self):
        cases = (
            ("one two three", 3),
            ("one", 1),
            ("", 0),
            (" \t\n", 0),
            ("  one\t\ttwo\nthree  ", 3),
            ("one\u00a0two\u2003three", 3),
            ("hello,world! don't re-enter", 3),
        )
        for sentence, expected in cases:
            with self.subTest(sentence=sentence):
                self.assertEqual(count_words(sentence), expected)


class TestCelsiusToFahrenheit(unittest.TestCase):
    def test_converts_reference_temperatures(self):
        cases = (
            (0, 32),
            (100, 212),
            (-40, -40),
            (-20, -4),
            (0.125, 32.225),
            (-273.15, -459.67),
        )
        for celsius, expected in cases:
            with self.subTest(celsius=celsius):
                self.assertAlmostEqual(celsius_to_fahrenheit(celsius), expected)
