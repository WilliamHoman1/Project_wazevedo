## Problem 2 -  Troubleshoot a Body Mass Index Application - 7.5pts
- **Attributes:**  [Unit Test(s) Provided] - [AI - Research Only] - [Extended Description Req.]
- **Provided File:** `src/problem_2.py`
- **Provided Tests:** `tests/test_problem_2.py`

Suppose you are a developer working on a health application that calculates the body mass index based on the information
from the following [reference from the CDC website](https://www.cdc.gov/growth-chart-training/hcp/using-bmi/body-mass-index.html).

The equation to calculate BMI is given as the following:

$$BMI = \frac{weight}{height^2}\times 703$$

Your coworker wrote a quick program to do so, but it does not seem to give the right answer. For example:

```text
Enter your height: 70
Enter your weight: 150
The BMI is 105450.0
```
When the BMI should be around 21.5. 

### Point Breakdown:
1. [6pts] Troubleshoot their code in `problem_2.py` so that it produces the text formatted as intended.
2. [1.5pts] Write in the extended description of a commit how you troubleshooted the program.
