import unittest
from src.main import parse_guess, compare_guess

class TestGameLogic(unittest.TestCase):
    def test_parse_guess_valid(self):
        self.assertEqual(parse_guess("25", 100), 25)

    def test_parse_guess_invalid(self):
        self.assertIsNone(parse_guess("abc", 100))
        self.assertIsNone(parse_guess("0", 100))
        self.assertIsNone(parse_guess("101", 100))

    def test_compare_guess(self):
        self.assertEqual(compare_guess(50, 20), "rendah")
        self.assertEqual(compare_guess(50, 80), "tinggi")
        self.assertEqual(compare_guess(50, 50), "benar")

if __name__ == "__main__":
    unittest.main()