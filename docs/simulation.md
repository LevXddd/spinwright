# Simulation Principles

The simulator generates random outcomes according to
a predefined probability distribution.

## Probability Distribution

| Symbol | Probability | Integer range |
| :---: | :---: | :---: |
| A | 50% | 1–50 |
| B | 30% | 51–80 |
| C | 20% | 81–100 |

## Method 1 - Cumulative Probabilities 
Each symbol is assigned a range of integers based on its probability.



```python
import random
number = randon.randing(1,100)
if number <= 50:
  print("A")
elif number <= 80:
  print("B")
else:
  print("C") 
```

## Method 2 - Weighed Random Selection

Python provised a built-in function that allows random selection based on predefined weights.

```python
import random

symbols = ["A", "B", "C"]
weights = [50, 30, 20]

result = random.choices(symbols, weights=weights)

print(result[0])
```



Both methods generate outcomes according to the
same probability distribution.


## Method 3 - Cumulative Probabilities in C

The same principle can also be implemented in C.
A pseudo-random integer between 1 and 100 is
generated and mapped to a symbol according to
its assigned probability range.

This example demonstrates the basic implementation
of a weighted random selection in C.

The rand() function in C has the following syntax: int rand(void); void means that it does not take any argument. The functions returns a pseudo-random integer between 0 and RAND_MAX. The value of RAND_MAX depends on the system
The result of rand() can be limited for a required range with the modulo operator (%)

For example, suppose that int n = rand() assigns the value 2543 to n. However, the required value is an integer between 1 and 100 (inclusive). This can be achieved by dividing 2543 by 100 and using the remainder

$$
2543 = 25 \cdot 100 + 43
$$

When a non-negative integer is divided by 100, the remainder can only range from 0 to 100. Therefore, 1 is added to obtain a range from 1 too 100 (inclusive)

```python
int n = rand() % 100 + 1;

If rand() returned 2543:
int n = 2543 % 100 + 1;
int n = 43 + 1;
int n = 44;
```
However, a new problem arises. Each value returned by rand() is computed from the previous value. For example, if the previous value is 2543, the next value is computed by the following simplified rule:

\[
x_{next}=(x_{previous}\cdot3+1)\bmod10
\]

This causes two problems. First, the values are not independent, because each value is computed from the previous one. Second, the sequence is fixed: the same seed always produces the same numbers. For example, with seed 1, the program prints the same values on every run.


Seed: 1

4334
7215
1832

Seed: 1

4334
7215
1832

Seed: 1

4334
7215
1832


Therefore, the seed mush change on each one. One solution is to use the current time, which the time() function from <time.h> returns as the number of seconds elapsed since 1 January 1970.


