import unittest
import random
import simulator


class TestSimulator(unittest.TestCase):

    def setUp(self):
        self.symbols = ["A", "B", "C"]
        self.weights = [50, 30, 20]
        self.rng = random.Random(42)

    def test_spin(self):
        result = simulator.spin(self.symbols, self.weights, self.rng)
        self.assertIn(result, self.symbols)

    def test_simulate(self):
        counts = simulator.simulate(self.symbols, self.weights, self.rng, 1000)
        self.assertEqual(sum(counts.values()), 1000)

    def test_expected_counts(self):
        expected = simulator.expected_counts(self.symbols, self.weights, 1000)
        self.assertEqual(expected, {"A": 500, "B": 300, "C": 200})

    def test_chi_square(self):
        observed = {"A": 540, "B": 270, "C": 190}
        expected = {"A": 500, "B": 300, "C": 200}
        self.assertAlmostEqual(simulator.chi_square(observed, expected), 6.7)

    def test_degrees_of_freedom(self):
        self.assertEqual(simulator.degrees_of_freedom(self.symbols), 2)

    def test_p_value(self):
        self.assertAlmostEqual(simulator.p_value(6.7, 2), 0.03508, places=4)

    def test_detecting_bias(self):
        self.assertTrue(simulator.detecting_bias(0.01))
        self.assertFalse(simulator.detecting_bias(0.1))


if __name__ == "__main__":
    unittest.main()
