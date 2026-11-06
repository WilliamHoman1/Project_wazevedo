import unittest

import problem_2


class TestProblem_2(unittest.TestCase):

    def test_number_response(self):
        """Tests values where the response should be a number"""
        for i in (1, 2, 4, 7, 8, 11, 13, 14, 16, 17, 19):
            self.assertEqual(i, problem_2.fizzbuzz_response(i))

    def test_fizz_response(self):
        """Tests values where the response should be fizz"""
        for i in (3, 6, 9, 12, 18):
            self.assertEqual("Fizz", problem_2.fizzbuzz_response(i))

    def test_buzz_response(self):
        """Tests values where the response should be buzz"""
        for i in (5, 10, 20, 25):
            self.assertEqual("Buzz", problem_2.fizzbuzz_response(i))

    def test_fizzbuzz_response(self):
        """Tests values where the response should be FizzBuzz"""
        for i in (15, 30, 45, 60, 75, 90):
            self.assertEqual("FizzBuzz", problem_2.fizzbuzz_response(i))

if __name__ == '__main__':
    unittest.main()
