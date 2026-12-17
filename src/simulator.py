import random

def spin(symbols:list, weights:list, rng: random.Random):
  return rng.choices(symbols, weights=weights)[0]


def simulate(symbols:list, weights:list, rng: random.Random, n:int):
  gambling = {}
  for symbol in symbols:
    gambling[symbol] = 0
    
  for i in range(n):
    result = spin(symbols, weights, rng)
    gambling[result] += 1
    
  return gambling






if __name__ == "__main__":
  symbols = ["A", "B", "C"]
  weights = [50, 30, 20]
  rng = random.Random(42)
  print(simulate(symbols, weights, rng, 1000))




