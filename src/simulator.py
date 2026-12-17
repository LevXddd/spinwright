import random

def spin(symbols:list, weights:list, rng: random.Random):
  return rng.choices(symbols, weights=weights)[0]


if __name__ == "__main__":
  symbols = ["A", "B", "C"]
  weights = [50, 30, 20]
  rng = random.Random(42)
  for i in range(10):
    print(spin(symbols, weights, rng))
