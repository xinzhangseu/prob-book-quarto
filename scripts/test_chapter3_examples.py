"""Independent exact checks of finite and polynomial examples in Chapter 3."""

from fractions import Fraction as F
from itertools import permutations, product
from math import comb
import unittest


def mean(values):
    return sum(values, F(0)) / len(values)


class ChapterThreeExamplesTest(unittest.TestCase):
    def test_dice_conditional_prediction(self):
        points = list(range(1, 7))
        m = mean(points)
        variance = mean([(x - m) ** 2 for x in points])
        predictions = [mean([y for y in points if y % 2 == x % 2]) for x in points]
        error = mean([(x - z) ** 2 for x, z in zip(points, predictions)])
        explained = mean([(z - m) ** 2 for z in predictions])
        self.assertEqual((m, variance, error, explained), (F(7, 2), F(35, 12), F(8, 3), F(1, 4)))
        self.assertEqual(variance, error + explained)

    def test_random_permutation_fixed_points(self):
        for n in range(2, 7):
            counts = [sum(i == j for i, j in enumerate(p)) for p in permutations(range(n))]
            self.assertEqual(mean(counts), 1)
            self.assertEqual(mean([(x - 1) ** 2 for x in counts]), 1)

    def test_dependent_random_count_counterexample(self):
        totals = []
        counts = []
        for x1, x2 in product([-1, 1], repeat=2):
            n = 1 if x2 == 1 else 2
            totals.append(x1 + (x2 if n == 2 else 0))
            counts.append(n)
        self.assertEqual(mean(totals), F(-1, 2))
        self.assertEqual(mean(counts), F(3, 2))

    def test_uniform_binomial_mixture_by_polynomial_integration(self):
        for n in [1, 2, 5, 8]:
            probabilities = []
            for k in range(n + 1):
                # Integrate C(n,k) x^k (1-x)^(n-k) after expanding the polynomial.
                probability = comb(n, k) * sum(
                    (F((-1) ** j * comb(n - k, j), k + j + 1) for j in range(n - k + 1)), F(0)
                )
                probabilities.append(probability)
            self.assertEqual(probabilities, [F(1, n + 1)] * (n + 1))
            expectation = sum(F(k) * p for k, p in enumerate(probabilities))
            variance = sum((F(k) - expectation) ** 2 * p for k, p in enumerate(probabilities))
            self.assertEqual(expectation, F(n, 2))
            self.assertEqual(variance, F(n * (n + 2), 12))

    def test_triangle_distribution_integrals(self):
        # Integrate f_Y(y)=2y and f_X(x)=2(1-x) on (0,1) independently.
        ey, ey2 = F(2, 3), F(1, 2)
        ex = 2 * (F(1, 2) - F(1, 3))
        ex2 = 2 * (F(1, 3) - F(1, 4))
        variance = ex2 - ex ** 2
        within = ey2 / 12
        between = (ey2 - ey ** 2) / 4
        self.assertEqual((ex, variance, within, between), (F(1, 3), F(1, 18), F(1, 24), F(1, 72)))
        self.assertEqual(variance, within + between)


if __name__ == "__main__":
    unittest.main()
