## Problem 2 - Triangle Classification - 12.5pts
- **Attributes:**  [Unit Test(s) Provided] - [AI - Research Only]
- **Provided File:** `src/problem_four.py`
- **Provided Tests:** `tests/test_problem_four.py`

Suppose you are working on a program that determines the type of triangle based on the lengths of it sides. In
this case, the program needs to determine the following situations:

1. An **equilateral** triangle: All 3 sides are equal length.
2. An **isosceles** triangle: 2 of the sides are equal length.
3. A **scalene** triangle: None of the sides are equal length.
4. The input was invalid. This could be because:
    * One or more lengths are negative.
    * The lengths of the triangle sides do not adhere to the triangle inequality rule:
      * The sum of the lengths of any two sides must be greater than the other side.

To complete the program, finish the `classify_triangle(a, b, c)` function in `problem_four.py`
such that it returns a string with the name of the kind of triangle given the length of 3 sides: a, b, and, c.
The name should start with a capital letter. For example, if the triangle is isosceles your function
should return "Isosceles". You may write other functions that `classify_triangle` uses to organize
your code, but the unit tests focus on the `classify_triangle` function in particular.

*Math Lore: Note 1.* For the purposes of this assignment, we want to prioritize calling a triangle equilateral over calling it
isosceles. So we are using a definition where 2 sides are of equal length (the definition
Euclid uses in the [Elements - eBook Link](https://www.gutenberg.org/ebooks/21076)). You might also see definitions of an isosceles
triangle as 2 *or more* sides being equal length, in which an equilateral
triangle would be one case of an isosceles triangle (ex/ [WolfRam MathWorld - Article](https://mathworld.wolfram.com/IsoscelesTriangle.html)). Your program should **not** indicate that a triangle with 3 equal
length sides is isosceles. For more reading on the lore of isosceles triangles, the [Wikipedia article on Isosceles triangles](https://en.wikipedia.org/wiki/Isosceles_triangle)
has some nice references and background.

```text
Project Gutenberg Notice: This eBook is for the use of anyone anywhere in the United States
and most other parts of the world at no cost and with almost no restrictions whatsoever.
You may copy it, give it away or re-use it under the terms of the Project Gutenberg License
included with this eBook or online at www.gutenberg.org. If you are not located in the United
States, you will have to check the laws of the country where you are located before using this eBook.
```

*Math Lore: Note 2.* We are using a version of the triangle inequality rule that excludes degenerate triangles by saying
*greater than* instead of *greater than or equal to*. This is to simplify the problem a bit. If you want to
read more about the lore of triangle inequality, the [Wikipedia article on triangle inequality](https://en.wikipedia.org/wiki/Triangle_inequality) is
pretty good with lots of background information and references.

### Point Breakdown:
1. [10.5pts] Complete the triangle classification program as described above.
2. [2pts] Ensure that your program is well documented. This means that you have written comments in your code that
describe how the logic of your code works. 
