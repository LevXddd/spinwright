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





