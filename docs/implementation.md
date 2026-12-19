# Implementation Notes

This document explains how each function in `src/simulator.py`
works, including Python syntax, mathematical formulas,
and the reasoning behind implementation decisions.

## Table of Contents

1. [spin()](#1-spin)
2. [simulate()](#2-simulate)
3. [expected_counts()](#3-expected_counts)
4. [chi_square()](#4-chi_square)
5. [degrees_of_freedom()](#5-degrees_of_freedom)
6. [p_value()](#6-p_value)
7. [detecting_bias()](#7-detecting_bias)
8. [experiments()](#8-experiments)

## 1. spin()

```python
def spin(symbols: list, weights: list, rng: random.Random):
    return rng.choices(symbols, weights=weights)[0]
```

### Random Number Generation

`random` is a Python module, while `Random` is a class
within this module. `rng` is an instance of this class.

For testing, we use 42 as the seed to generate a
reproducible random sequence.

```python
rng = random.Random(42)
```

If the results change while using the same random sequence,
we will know that the changes were caused by our modifications,
rather than randomness.

In the future, this will become an optional setting
for testing and debugging.

### Weighted Random Selection

The syntax of the choices() method:

```python
random.choices(population, weights=None, *, cum_weights=None, k=1)
```

For now, it is important to understand the first, second,
and last parameters:

- `population` - a sequence of elements from which we select.
- `weights` - the relative weights of each element.
  By default, if we provide three elements without weights,
  each has a 33.33% chance of being selected.
- `k` — the number of random selections made per call.

Since k=1 by default, we get a list containing one element.
We use [0] to extract that element from the list.

## 2. simulate()

```python
def simulate(symbols:list, weights:list, rng = random.Random, n:int):
    counts = {}
    for symbol in symbols:
        counts[symbol] += 1
    return counts
```
We already understand symbols, weights, and rng.
The only new parameter is n:int -> it represents the number of spins that will be performed using the function spin().
First of all, there is created an empty dictionary that is assigned an initial count of zero to each symbol.
For example, if symbols = ["A", "B", "C"], there will be the following result
```python
{"A": 0, "B": 0, "C" = 0}
```
Instead of calling spin() once, it is called n times. If the function spin() returns "B", then:
```python
counts[result] =+
```
Becomes:
```counts["B"] += 1```

After completing all iterations, there will be returned the dictionary that contains the number of occurrences of each symbol. 



## 3. expected_counts()

Unlike the previous function, expected_counts() does not generate random numbers. Instead, it calculates how many times each symbol is expected to appear in n draws.

For example, if n = 1000, expected_counts() returns 500 for A, 300 for B, and 200 for C

```python
def expected_counts(symbols: list, weights: list, n: int):
    expected = {}
    total = sum(weights)

    for i in range(len(symbols)):
        formula = n * (weights[i] / total)
        expected[symbols[i]] = formula

    return expected
```
This function does not use an RNG, because it does not to generate random numbers. For the same input, expected_counts() always returns the same result.

Consider the following input:
``` python
symbols = ["A", "B", "C"]
weights = [50, 30, 20]
```

```python
n = 1000
total = 100
expected = {}
```
First, the function `len(symbols)` returns the number of elements in the list, which is 3 in this example. Second, the loop is therefore equivalent to `for i in range(3):'.











## 4. chi_square()
Unlike the previous function, the function chi_square() is made for statistical analysis. 
```python
def chi_square(observed: dict, expected: dict):
    total = 0

    for symbol in observed:
        result = (observed[symbol] - expected[symbol]) ** 2 / expected[symbol]
        total += result

    return total
```
Consider the following input for parameters:
```python
observed = simulate(symbols, weights, rng, 1000)
expected = expected_counts(symbols, weights, 1000)
```

There is used the following formula that is known as **"Pearson's Chi-Square test"**:

$$
\chi^2 = \sum \frac{(O_i - E_i)^2}{E_i}
$$

- $O$ - observed count
- $E$ - expected count
- $\sum$ - the sum of the results
- $\chi^2$ - the final statistic

The chi-square statistic measures the difference between the expected and the observed data. This is relevant for systems used in casinos and other gambling applications.

### Example

Let's consider the following input:

| Symbol | Expected (E) | Observed (O) |
|:------:|-------------:|-------------:|
| A      | 500          | 480          |
| B      | 300          | 308          |
| C      | 200          | 212          |

First, we calculate the difference $O - E$ for each symbol:

$$
\begin{aligned}
A &: 480 - 500 = -20 \\
B &: 308 - 300 = 8 \\
C &: 212 - 200 = 12
\end{aligned}
$$

Positive and negative differences cancel each other. To avoid this, we square each difference:

$$
\begin{aligned}
(-20)^2 &= 400 \\
8^2 &= 64 \\
12^2 &= 144
\end{aligned}
$$

### Consider the following input:

**Situation 1**

- Expected: 100
- Observed: 80
- Deviation: 20

$$
\frac{(80-100)^2}{100} = 4
$$

**Situation 2**

- Expected: 1000
- Observed: 980
- Deviation: 20

$$
\frac{(980-1000)^2}{1000} = 0.4
$$

However, squaring alone is not enough. In Situation 1 and Situation 2, the deviation is the same (20); however, the contribution to $\chi^2$ differs: 4 in Situation 1 and 0.4 in Situation 2.

### Calculation

**Symbol A:**

$$
\frac{(480-500)^2}{500}
=\frac{400}{500}=0.8
$$

**Symbol B:**

$$
\frac{(308-300)^2}{300}
=\frac{64}{300}\approx 0.2133
$$

**Symbol C:**

$$
\frac{(212-200)^2}{200}
=\frac{144}{200}=0.72
$$

The following:

$$
\chi^2 = 0.8 + 0.2133 + 0.72
$$

$$
\boxed{\chi^2 \approx 1.7333}
$$

For three symbols, the number of degrees of freedom is 3 - 1 = 2. At the significance level 0.05, the critical value is 5.991. Because $$ x^2 $$ = 1.733 < 5.991, the difference between the observed and expected counts is not statistically significant 




## 5. degrees_of_freedom()

## 6. p_value()

## 7. detecting_bias()

## 8. experiments()
