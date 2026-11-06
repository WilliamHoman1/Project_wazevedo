import importlib.resources
import unittest

import problem_1


class TestProblem_1(unittest.TestCase):

    def test_update_log(self):
        """Tests the update_log function"""
        # Create an empty file
        with importlib.resources.path("test_files",
                                      "Test_Log.txt") as test_file:
            with open(test_file, 'w') as f:
                f.write("")
            problem_1.update_log("This is the first line",test_file)
            problem_1.update_log("This is the second line", test_file)
            problem_1.update_log("This is the third line", test_file)
            with open(test_file, 'r') as f:
                lines = f.readlines()
            expected = ["This is the first line\n",
                        "This is the second line\n",
                        "This is the third line\n"]
        self.assertListEqual(expected, lines)


if __name__ == '__main__':
    unittest.main()
