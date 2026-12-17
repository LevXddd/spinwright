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


## Method 3 - Cumulative Probabilities in C

The same principle can also be implemented in C. A pseudo-random integer between 1 and 100 is generated and mapped to a symbol according to its assigned probability range.

This example demonstrates the basic implementation of a weighted random selection in C.

### The `rand()` Function

The `rand()` function in C has the following syntax:

```c
int rand(void);
```

`void` means that it does not take any argument. The function returns a pseudo-random integer between 0 and `RAND_MAX`. The value of `RAND_MAX` depends on the system. The result of `rand()` can be limited for a required range with the modulo operator (`%`).

### Modulo Operator

For example, suppose that `int n = rand()` assigns the value 2543 to n. However, the required value is an integer between 1 and 100 (inclusive). This can be achieved by dividing 2543 by 100 and using the remainder.

$$
2543 = 25 \cdot 100 + 43
$$

When a non-negative integer is divided by 100, the remainder can only range from 0 to 100. Therefore, 1 is added to obtain a range from 1 to 100 (inclusive).

```c
int n = rand() % 100 + 1;
```

If `rand()` returned 2543:

```c
int n = 2543 % 100 + 1;
// 43 + 1
// 44
```

```mermaid
flowchart LR
    A["rand(): 2543"] --> B["2543 % 100"]
    B --> C["43"]
    C --> D["43 + 1"]
    D --> E["44"]
```

### Pseudo-Random Number Generation

However, a new problem arises. Each value returned by `rand()` is computed from the previous value. For example, if the previous value is 2543, the next value is computed by the following simplified rule:

$$
x_{next}=(x_{previous}\cdot3+1)\bmod10
$$

```mermaid
flowchart LR
    A["Seed: 1"] --> B["4"]
    B --> C["3"]
    C --> D["0"]
    D --> A
```

This causes two problems. First, the values are not independent, because each value is computed from the previous one. Second, the sequence is fixed: the same seed always produces the same numbers. For example, with seed 1, the program prints the same values on every run.

### Seed

| | Run 1 | Run 2 | Run 3 |
| :--- | ---: | ---: | ---: |
| Seed | 1 | 1 | 1 |
| First value | 4334 | 4334 | 4334 |
| Second value | 7215 | 7215 | 7215 |
| Third value | 1832 | 1832 | 1832 |

```mermaid
flowchart TD
    A["Seed: 1"] --> B["Run 1"]
    A --> C["Run 2"]
    A --> D["Run 3"]

    B --> E["4334, 7215, 1832"]
    C --> F["4334, 7215, 1832"]
    D --> G["4334, 7215, 1832"]
```

### Time-Based Seed

Therefore, the seed mush change on each one. One solution is to use the current time, which the `time()` function from `<time.h>` returns as the number of seconds elapsed since 1 January 1970.

The time(NULL) function returns the number of seconds
elapsed since 1 January 1970 (UTC) on Unix-based systems.

NULL indicates that no pointer is provided for storing
the result.

The returned value is converted to an unsigned integer
and passed to srand() as the seed.

```C
#include <stdlib.h>
#include <time.h>

srand((unsigned)time(NULL));
int n = rand() % 100 + 1; ```
