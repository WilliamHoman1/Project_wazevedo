## Problem 1 - Complete the Temperature Converter Program - 10pts
- **Attributes:**  [Unit Test(s) Provided] - [AI - Research Only]
- **Provided File:** `src/problem_three.py`
- **Provided Tests:** `tests/test_problem_three.py`

Suppose that you are working on a unit converter program that takes
Fahrenheit and converts it to either Kelvin or Celsius. The functions
to do the conversions are complete and your task is to work on a menu
system to guide a user to select what to convert to or exit the program.

The program should behave as shown in the following example for converting
Fahrenheit to Celsius:

```text
Welcome to the Temperature Application 🌡

This app can convert Fahrenheit to and from Celsius
or Kelvin.

Select one of the options:

1. Convert Fahrenheit to Celsius
2. Convert Fahrenheit to Kelvin
3. Convert Celsius to Fahrenheit
4. Convert Kelvin to Fahrenheit 

Enter your choice: 1 [USER INPUT]
Enter the temperature to convert: 50 [USER INPUT]
Conversion result: 10.0

Process finished with exit code 0
```

Given the choice a user picks, it should perform the appropriate 
temperature conversions. Complete the `main` function such that
it picks the proper unit conversion function to use and then returns
the correct conversion result. The final print statement should be
as follows: `print(f"Conversion result: {result}")` to ensure that
it matches the expectations of the unit tests.

### Point Breakdown
1. [8pts] Complete the `main` function so that it performs as indicated above and
passes the provided unit tests.
2. [2pts] Ensure that your program is well documented. This means that you added comments in the
`main` function to describe the logic of the code you wrote.

