## Problem 1 - Refactor: Output Formatting - 5pts
- **Attributes:**  [Unit Test(s) Provided] - [AI - Research Only]
- **Provided File:** `src/problem_one.py`
- **Provided Tests:** `tests/test_problem_one.py`

In this problem, another programmer is working on a function that produces some initial text for a login screen.
The function seems to work, but it also uses a bunch of print statements, which does not pass the code standards for the
company you are working at.

Refactor the program in the provided source code file so that the `print_login_message` function uses a single, f-string text block instead of multiple
print statements. Be sure that the behavior of the program does not change. 

### Point Breakdown:
1. [5pts] - You refactor the `print_login_message` to use a single print statement for an f-string text block rather than the multiple
print statements in the code currently. The code still passes the unit tests.

> [!important]
> The unit tests for this problem pass from the start. There are no unit tests given
that see if you used an f-string or multiline string. Your goal is to refactor the
program while still having it pass the tests.
