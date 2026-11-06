import inspect
import unittest
import unittest.mock
from io import StringIO
from unittest import mock
from unittest.mock import patch

import problem_1


class TestProblem_1(unittest.TestCase):

    @mock.patch('problem_1.input', create=True)
    def test_f_to_c(self, mocked_input):
        """Tests conversion of Fahrenheit to Celsius."""
        mocked_input.side_effect = ["1", "100"]
        with patch('sys.stdout', new_callable=StringIO) as mock_stdout:
            problem_1.main()
            program_answer = mock_stdout.getvalue().strip()
            program_result = program_answer.split("\n")[-1]
            self.assertEqual("Conversion result: 37.78",
                             program_result)

    @mock.patch('problem_1.input', create=True)
    def test_f_to_k(self, mocked_input):
        """Tests conversion of Fahrenheit to Kelvin."""
        mocked_input.side_effect = ["2", "50"]
        with patch('sys.stdout', new_callable=StringIO) as mock_stdout:
            problem_1.main()
            program_answer = mock_stdout.getvalue().strip()
            program_result = program_answer.split("\n")[-1]
            self.assertEqual("Conversion result: 283.15",
                             program_result)

    @mock.patch('problem_1.input', create=True)
    def test_c_to_f(self, mocked_input):
        """Tests conversion of Celsius to Fahrenheit."""
        mocked_input.side_effect = ["3", "0"]
        with patch('sys.stdout', new_callable=StringIO) as mock_stdout:
            problem_1.main()
            program_answer = mock_stdout.getvalue().strip()
            program_result = program_answer.split("\n")[-1]
            self.assertEqual("Conversion result: 32.0",
                             program_result)

    @mock.patch('problem_1.input', create=True)
    def test_k_to_f(self, mocked_input):
        """Tests conversion of Kelvin to Fahrenheit."""
        mocked_input.side_effect = ["4", "300"]
        with patch('sys.stdout', new_callable=StringIO) as mock_stdout:
            problem_1.main()
            program_answer = mock_stdout.getvalue().strip()
            program_result = program_answer.split("\n")[-1]
            self.assertEqual("Conversion result: 80.33",
                             program_result)

    @mock.patch('problem_1.input', create=True)
    def test_invalid_input_menu(self, mocked_input):
        """Tests invalid input for the selection menu."""
        mocked_input.side_effect = ["50"]
        with patch('sys.stdout', new_callable=StringIO) as mock_stdout:
            problem_1.main()
            program_answer = mock_stdout.getvalue().strip()
            program_result = program_answer.split("\n")[-1]
            self.assertEqual("Invalid Input",
                             program_result)


if __name__ == '__main__':
    unittest.main()