import unittest

import problem_2


class TestProblem_2(unittest.TestCase):
    def test_equilateral(self):
        """Tests for an equilateral triangle"""
        self.assertEqual("Equilateral",
                         problem_2.classify_triangle(2, 2, 2))

    def test_isosceles(self):
        """Tests for a isosceles triangle"""
        self.assertEqual("Isosceles",
                         problem_2.classify_triangle(5, 5, 7))

    def test_scalene(self):
        """Tests for a scalene triangle"""
        self.assertEqual("Scalene",
                         problem_2.classify_triangle(2, 3, 4))

    def test_invalid_negative(self):
        """Tests for an invalid triangle with negative numbers"""
        self.assertEqual("Invalid",
                         problem_2.classify_triangle(-10, -10, -10))

    def test_invalid_triangle_inequality(self):
        """Tests for an invalid triangle - breaks triangle inequality"""
        self.assertEqual("Invalid",
                         problem_2.classify_triangle(5, 1, 100))


if __name__ == '__main__':
    unittest.main()
