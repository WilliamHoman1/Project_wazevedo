import inspect
import unittest
from io import StringIO

import problem_1
from unittest.mock import patch
from pathlib import Path


class TestProblem_1(unittest.TestCase):
    """Tests if problem 1 prints the login screen as expected"""

    def test_bob_500(self):
        """Tests the program with bob and 500"""
        with patch('sys.stdout', new_callable=StringIO) as mock_stdout:
            problem_1.print_login_message("Bob", 500)
            result = inspect.cleandoc("""
                Big Bank Incorporated 🏦
                Welcome Bob!
                Your balance is: 500

                Press any key to continue...""")
            self.assertEqual(result, mock_stdout.getvalue().strip())

    def test_alice_1000(self):
        """Tests the program with alice and 1000"""
        with patch('sys.stdout', new_callable=StringIO) as mock_stdout:
            problem_1.print_login_message("Alice", 1000)
            result = inspect.cleandoc("""
                Big Bank Incorporated 🏦
                Welcome Alice!
                Your balance is: 1000

                Press any key to continue...""")
            self.assertEqual(result, mock_stdout.getvalue().strip())


if __name__ == '__main__':
    unittest.main()
