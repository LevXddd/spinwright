import random
import math
from scipy.stats import chi2   

def p_value(chi, df):
    return chi2.sf(chi, df)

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
