import unittest

import problem_1


class TestProblem_1(unittest.TestCase):

    def test_list_a(self):
        """Tests if the function finds the longest word length in list_a"""
        list_a = ["This", "is", "a", "list", "of", "words"]
        self.assertEqual(5, problem_1.length_of_the_longest_word(list_a))

    def test_list_b(self):
        list_b = ["Computer", "Science"]
        self.assertEqual(8, problem_1.length_of_the_longest_word(list_b))

    def test_empty_list(self):
        self.assertEqual(0, problem_1.length_of_the_longest_word([]))

    def test_docstring_edited(self):
        """Has the docstring been updated?"""
        docstring = """Update this docstring!"""
        self.assertNotEqual(docstring, problem_1.length_of_the_longest_word.__doc__)

    def test_docstring_exists(self):
        """Do you still have a docstring?"""
        self.assertIsNotNone(problem_1.length_of_the_longest_word.__doc__)


if __name__ == '__main__':
    unittest.main()
