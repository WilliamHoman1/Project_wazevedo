## Problem 2 - Complete a Greeting Card Application - 12.5pts
- **Attributes:**  [Unit Test(s) Provided] - [AI - Research Only] - [Extended Description Req.]
- **Provided File:** `src/problem_2.py`
- **Provided Tests:** `tests/test_problem_2.py`

>Note: For this problem, there are instructions to disable the ASCII art if you wish by commenting out lines 31-36 in the
>source code file.The lines printed all need to be the same length regardless of the name provided, which can be checked
>with the print statements in lines 39-42 and calculated from lines 24-27. The ASCII art itself is given as a motivational
>scenario but is not mechanically required and completely optional.

This problem has you put together the concepts of the previous problems into a greeting card with a border. The goal
is that a user will enter a name and your program will print out a greeting card from Alice as follows:

Example 1: User types in Bob
```text
Input a name: Bob
ASCII Art: Birthday Card from Alice
|----------------------|
| Happy Birthday, Bob! |
| From Alice.          |
|----------------------|

Top Line Length: 24
Happy Birthday Line Length: 24
From Alice Line Length: 24
Bottom Line Length: 24
```

Example 2: User types in Rebecca
```text
Input a name: Rebecca
ASCII Art: Birthday Card from Alice
|--------------------------|
| Happy Birthday, Rebecca! |
| From Alice.              |
|--------------------------|

Top Line Length: 28
Happy Birthday Line Length: 28
From Alice Line Length: 28
Bottom Line Length: 28
```

Any name should work, and the border should automatically adjust such that it produces left and right borders that are
vertically straight and the top and bottom ones reach the left and right borders. This means that the length of each
line used to draw the box is the same, as shown in the information printed afterward.

The problem is that this code is unfinished. The person that wrote it has it using hardcoded values so that it works
when the person enters a 3 letter name like Bob, but it won't work with a longer name like Rebecca. See the following
examples:

Current status (Only works with 3-letter names - You need to fix this)

Example 1: User types in Bob
```text
Input a name: Bob
ASCII Art: Birthday Card from Alice
|----------------------|
| Happy Birthday, Bob! |
| From Alice.          |
|----------------------|

Top Line Length: 24
Happy Birthday Line Length: 24
From Alice Line Length: 24
Bottom Line Length: 24
```

Example 2: User types in Rebecca
```text
Input a name: Rebecca
ASCII Art: Birthday Card from Alice
|----------------------|
| Happy Birthday, Rebecca! |
| From Alice.          |
|----------------------|

Top Line Length: 24
Happy Birthday Line Length: 28
From Alice Line Length: 24
Bottom Line Length: 24
```

### Point Breakdown:
1. [9pts] Troubleshoot and complete the `print_greeting_card` function so that it function as intended.
   - The program should pass the provided unit tests.
   - The lengths of the lines printed for the card should all be the same regardless of the length of the name given.
Visually, this would mean that the borders of the box on the left and right should form straight, vertical lines.
   - You should complete the problem by calculating what the values should be for the `top_dashes`, `alice_space`, and
`bottom_dashes` variables. Points may be deducted if you scrap this framework entirely and do the problem completely differently.
2. [3.5pts] Write in the extended description of a commit how you completed and troubleshooted the program.

