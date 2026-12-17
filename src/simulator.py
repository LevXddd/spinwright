import random
import math

def spin(symbols:list, weights:list, rng: random.Random):
  return rng.choices(symbols, weights=weights)[0]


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




if __name__ == "__main__":
  symbols = ["A", "B", "C"]
  weights = [50, 30, 20]
  biased_weights = [56, 20, 24]
  rng = random.Random(42)
  reference = simulate(symbols, weights, rng, 1000)
  biased = simulate(symbols, biased_weights, rng, 1000)
  observed = {"A": 480, "B": 308, "C": 212}
  expected = {"A": 500, "B": 300, "C": 200}
  reference_chi = chi_square(reference, expected)
  biased_chi = chi_square(biased, expected)
  
  print(detecting_bias(p_value(reference_chi)))
  print(detecting_bias(p_value(biased_chi)))
