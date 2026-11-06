""" Troubleshoot FizzBuzz

The game of FizzBuzz is a counting game that is often used
in introductory technical interviews. The program is supposed
to count to a given number and .print Fizz if a number is
divisible by 3, Buzz if it is divisible by 5, and FizzBuzz
if it is divisible by both 3 and 5.
"""


def fizzbuzz_response(number):
    """Returns the response for a value in fizzbuzz"""
    if number % 3 == 0:
        return "Fizz"
    elif number % 5 == 0:
        return "Buzz"
    elif number % 3 == 0 and number % 5 == 0:
        return "FizzBuzz"
    else:
        return number


def play_fizzbuzz(number):
    """Plays the game of fizzbuzz

    Plays fizzbuzz from 1 up to and including
    a given number.
    """
    for i in range(1, number + 1):
        print(fizzbuzz_response(i))
    return None  # Program complete!


if __name__ == '__main__':
    play_fizzbuzz(int(input("Pick a number to play FizzBuzz to: ")))
