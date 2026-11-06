"""  Greeting Card

Troubleshoot the greeting card program so that it functions
as intended based on the instructions.

Hint: Can you calculate what the values for the
top_space, bottom_space, and alice_space should be
based on the length of the name? You can use len(name)
to get the number of characters in the name. Think about
how the length of the name impacts the width of the box that
needs to be drawn.
"""


def print_greeting_card(name):
    """Prints a greeting card of any given name from Alice."""
    # You only have to edit the following 3 lines to solve this
    top_dashes = 22  # Amount of dashes to put at the top border
    alice_space = 10  # Amount of space to put after From Alice.
    bottom_dashes = 22  # Amount of dashes to put at the bottom border

    # These impact the following, you can calculate the number of
    # characters required by examining the following. Do not edit this
    # section!
    top_line = "|" + '-' * top_dashes + '|'
    happy_birthday_line = '| Happy Birthday, ' + name + '! |'
    from_alice_line = "| From Alice." + " " * alice_space + "|"
    bottom_dashes_line = "|" + '-' * bottom_dashes + '|'

    # Which can be printed to draw the box following lines
    # Note, this is optional, you may comment out the following 6 lines
    print("ASCII Art: Birthday Card from Alice")
    print(top_line)
    print(happy_birthday_line)
    print(from_alice_line)
    print(bottom_dashes_line)
    print("")

    # Which have the following line lengths
    print("Top Line Length:", len(top_line))
    print("Happy Birthday Line Length:", len(happy_birthday_line))
    print("From Alice Line Length:", len(from_alice_line))
    print("Bottom Line Length:", len(bottom_dashes_line))

    # You do not need to edit this line, it is for the unit tests
    return top_line, happy_birthday_line, from_alice_line, bottom_dashes_line


if __name__ == '__main__':
    # The card border should adapt to the name size
    print_greeting_card(input("Input a name: "))