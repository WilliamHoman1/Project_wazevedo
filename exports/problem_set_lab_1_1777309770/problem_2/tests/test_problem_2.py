import unittest
import problem_2
import inspect


class TestProblem_2(unittest.TestCase):
    def test_one_match(self):
        """Tests a list with 1 match."""
        list_a = [2, 4, 6, 8, 10]
        self.assertListEqual([1],
                             problem_2.linear_search(list_a, 4))

    def test_two_matches(self):
        """Tests a list with 2 matches."""
        list_a = [100, 3, 5, 20, 5, 30]
        self.assertListEqual([2, 4],
                             problem_2.linear_search(list_a, 5))
        list_b = [100, 20, 30, 100, 5, -1]
        self.assertListEqual([0, 3],
                             problem_2.linear_search(list_b, 100))

    def test_no_match(self):
        """Tests a list with no match."""
        list_a = [10, 20, 30, 40, 50]
        self.assertListEqual([],
                             problem_2.linear_search(list_a, 100))

    def test_docstring_edited(self):
        """Has the docstring been updated?"""
        docstring = inspect.cleandoc("""Performs a linear search over a collection

        Given a list of values, returns the index of the
        first matching value. If no matches are found,
        the function returns -1.""")
        self.assertNotEqual(docstring, problem_2.linear_search.__doc__)

    def test_docstring_exists(self):
        """Do you still have a docstring?"""
        self.assertIsNotNone(problem_2.linear_search.__doc__)


if __name__ == '__main__':
    unittest.main()
