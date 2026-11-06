def count_word_frequency(text):
    """
    Count the frequency of each word in the given text.
    
    :param text: A string containing the text to analyze
    :return: A dictionary with words as keys and their frequencies as values
    """
    # Your code here
    pass


if __name__ == "__main__":
    sample_text = "Hello world! This is a test. Hello again, world."
    result = count_word_frequency(sample_text)
    print(f"Word frequencies: {result}")
    
    # Expected output: {'hello': 2, 'world': 2, 'this': 1, 'is': 1, 'a': 1, 'test': 1, 'again': 1}