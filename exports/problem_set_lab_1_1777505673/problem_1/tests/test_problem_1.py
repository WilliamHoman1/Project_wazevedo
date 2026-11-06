import problem_1
import pytest


class TestProblemPlaceholder:
    def test_simple_text(self):
        text = "hello world hello"
        expected = {'hello': 2, 'world': 1}
        assert problem_1.count_word_frequency(text) == expected

    def test_with_punctuation(self):
        text = "Hello, world! Hello again."
        expected = {'hello': 2, 'world': 1, 'again': 1}
        assert problem_1.count_word_frequency(text) == expected

    def test_case_insensitive(self):
        text = "Hello HELLO hello"
        expected = {'hello': 3}
        assert problem_1.count_word_frequency(text) == expected

    def test_empty_string(self):
        text = ""
        expected = {}
        assert problem_1.count_word_frequency(text) == expected

    def test_single_word(self):
        text = "python"
        expected = {'python': 1}
        assert problem_1.count_word_frequency(text) == expected
