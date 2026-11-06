"""Unit Tests for Problem Four"""

import unittest

import problem_2


class TestProblem_2(unittest.TestCase):
    """Tests if problem 4 behaves as expected for the greeting card application."""

    def test_one(self):
        """Tests if a name with 7 letters works"""
        lines = problem_2.print_greeting_card("Rebecca")
        # Expected lines include ASCII art for a box with
        # Happy Birthday, Rebecca! From Alice with the
        # expected line lengths.
        expected_lines = ["|--------------------------|",
                          "| Happy Birthday, Rebecca! |",
                          "| From Alice.              |",
                          "|--------------------------|"]
        counter = 1
        for actual, expected in zip(lines, expected_lines):
            self.assertEqual(len(actual),
                             len(expected),
                             msg=f"Line {counter} length differs. Yours is {len(actual)}, should be {len(expected)}")
            self.assertEqual(actual,
                             expected,
                             msg=f"The content in line {counter} differs. Only edit lines 18-20.")
            counter += 1

    def test_two(self):
        """Tests if a name with 7 letters works"""
        lines = problem_2.print_greeting_card("Bob")
        # Expected lines include ASCII art for a box with
        # Happy Birthday, Bob! From Alice with the
        # expected line lengths.
        expected_lines = ["|----------------------|",
                          "| Happy Birthday, Bob! |",
                          "| From Alice.          |",
                          "|----------------------|"]
        counter = 1
        for actual, expected in zip(lines, expected_lines):
            self.assertEqual(len(actual),
                             len(expected),
                             msg=f"Line {counter} length differs. Yours is {len(actual)}, should be {len(expected)}")
            self.assertEqual(actual,
                             expected,
                             msg=f"The content in line {counter} differs. Only edit lines 18-20.")
            counter += 1


if __name__ == '__main__':
    unittest.main()
