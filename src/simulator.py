import random
import math

def spin(symbols:list, weights:list, rng: random.Random):
  return rng.choices(symbols, weights=weights)[0]

'''
This works in the following way -> for testing, we use 42 as
the seed to generate a reproducible random sequence.

If the results change while using the same random sequence,
we will know that the changes were caused by our modifications,
rather than randomness.

In the future, this will become an optional setting for debugging.

random.choices(population, weights=None, *, cum_weights=None, k=1)

For now, it is important to understand the first, second,
and last parameters.

population = a sequence of elements from which we select.
weights = the relative probability of selecting each element.
By default, if we provide 3 elements, each has a 33.33% chance.
k = the number of random selections made per call.

Since k=1 by default, we get a list containing one element.
We use [0] to extract that element from the list.

'''

def simulate(symbols:list, weights:list, rng: random.Random, n:int):
  counts = {}
  for symbol in symbols:
    counts[symbol] = 0
    
  for i in range(n):
    result = spin(symbols, weights, rng)
    counts[result] += 1
    
  return counts

def expected_counts(symbols:list, weights:list, n:int):
  expected = {}
  total = sum(weights)
  for i in range(len(symbols)):
    formula = n * (weights[i] / total)
    expected[symbols[i]] = formula

  return expected

def chi_square(observed: dict, expected:dict):
  total = 0
  for symbol in observed:
    result = (observed[symbol] - expected[symbol]) ** 2 / expected[symbol]
    total += result

  return total

def degrees_of_freedom(symbols:list):
   df = len(symbols) - 1
   return df


def p_value(chi:float):
  return math.exp(-chi/2)

def detecting_bias(p:float, alpha: float = 0.05):
  return p < alpha

def experiments(symbols:list, weights:list, rng: random.Random, n:int, trials:int):
  flagged = 0 
  result = expected_counts(symbols, weights, n)
  for i in range(trials):
    observed = simulate(symbols, weights, rng, n)
    chi = chi_square(observed, result)
    p = p_value(chi)
    if detecting_bias(p):
      flagged += 1

  return flagged



if __name__ == "__main__":
  symbols = ["A", "B", "C"]
  weights = [50, 30, 20]
  rng = random.Random(42)
  
  print(experiments(symbols, weights, rng, 1000, 1000))
