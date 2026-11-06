## Problem 2 - Update the Linear Search Program - 7.5pts
- **Attributes:**  [Unit Test(s) Provided] - [AI - Research Only]
- **Provided File:** `src/problem_one.py`
- **Provided Tests:** `tests/test_problem_one.py`

In this problem, you are provided with a linear search program. In linear search, you are
provided with a collection of elements with the goal of determining the position of a
search value. The program iterates through each element and when it finds a match, it returns
the index position of the matching value.

But what if there are multiple matching values? Update the linear search program provided such
that it returns a list of index positions, where each index position is of a matching value. For
example:

```python
example_list = [100, 20, 30, 100, 5, -1]
print(linear_search(example_list, 100))
```

Should result in:
```text
[0, 3]
```

If there are no matching values, it should return an empty list.

### Point Breakdown:
1. [6pts] - You completed the program such that it works as described above. It should pass the provided
unit tests.
2. [1.5pt] - You updated the docstring of the linear_search function so that it describes the new behavior of the
function, returning a list of all matching values. It should not include parts of the old description that describe
behavior it no longer does, you must replace any information that is incorrect with the new functionality.
