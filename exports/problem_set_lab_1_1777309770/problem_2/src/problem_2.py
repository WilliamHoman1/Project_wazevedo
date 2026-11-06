""" Linear Search Update

The code provided here performs a linear search and
returns the first match. Update the program as indicated
in the instructions to find all matches and return a list
of their index positions.
"""


def linear_search(collection, target_value):
    """Performs a linear search over a collection

    Given a list of values, returns the index of the
    first matching value. If no matches are found,
    the function returns -1."""
    for idx in range(len(collection)):
        if collection[idx] == target_value:
            return idx
    return -1


def main():
    """Runs example uses of the linear search function"""
    example_list = [10, 5, 2, 20]
    print(linear_search(example_list, 5))
    example_list2 = [100, 20, 30, 100, 5, -1]
    print(linear_search(example_list2, 100))
    example_list3 = [10, 20, 30, 40, 50]
    print(linear_search(example_list3, 100))


if __name__ == '__main__':
    main()
