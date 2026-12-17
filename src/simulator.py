import random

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



if __name__ == "__main__":
  symbols = ["A", "B", "C"]
  weights = [50, 30, 20]
  biased_weights = [56, 20, 24]
  rng = random.Random(42)
  result = simulate(symbols, weights, rng, 1000)
  for i in result:
    print(f"{i}: {result[i]} times")
  result = simulate(symbols, biased_weights, rng, 1000)
  
  for i in result:
    print(f"{i}: {result[i]} times")

  print(expected_counts(symbols, biased_weights, 1000))
  print(expected_counts(symbols, weights, 1000))
