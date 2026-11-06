"""Unit tests for problem 3"""

import unittest

import problem_2


class TestProblem_2(unittest.TestCase):
    """Unit tests for problem three."""

    def test_one(self):
        """Tests if problem 3 behaves as expected for the body mass index calculation."""
        self.assertAlmostEqual(21.9, problem_2.body_mass_index(62, 120), places=1)

    def test_two(self):
        """Tests if problem 3 behaves as expected for the body mass index calculation."""
        self.assertAlmostEqual(23.1, problem_2.body_mass_index(72, 170), places=1)


if __name__ == '__main__':
    unittest.main()
