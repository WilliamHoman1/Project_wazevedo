""" Length of the Longest Word in a List

Given a list of words, the length_of_the_longest_word
should return the length of the longest word in the list.
If the list is empty, it should return 0.
"""


def length_of_the_longest_word(words):
    """Update this docstring!"""
    longest_word_length = 0
    return longest_word_length  # Placeholder


def main():
    list_a = ["This", "is", "a", "list", "of", "words"]
    print(length_of_the_longest_word(list_a))  # Should be 5
    list_b = ["Computer", "Science"]
    print(length_of_the_longest_word(list_b))  # Should be 8
    list_c = []
    print(length_of_the_longest_word(list_c))  # Should be 0


if __name__ == '__main__':
    main()
