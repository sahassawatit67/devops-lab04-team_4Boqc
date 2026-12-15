import unittest
from calculator import add, subtract, multiply, divide, power, modulo, average, percent, maximum


class TestCalculator(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(2, 3), 5)

    def test_subtract(self):
        self.assertEqual(subtract(5, 3), 2)

    def test_multiply(self):
        self.assertEqual(multiply(4, 3), 12)

    def test_divide(self):
        self.assertEqual(divide(6, 3), 2)
        with self.assertRaises(ValueError):
            divide(1, 0)

    def test_power(self):
        self.assertEqual(power(2, 3), 8)

    def test_modulo(self):
        self.assertEqual(modulo(7, 3), 1)
        with self.assertRaises(ValueError):
            modulo(7, 0)

    def test_average(self):
        self.assertEqual(average([2, 4, 6]), 4)
        with self.assertRaises(ValueError):
            average([])

    def test_percent(self):
        self.assertEqual(percent(25, 200), 12.5)
        with self.assertRaises(ValueError):
            percent(25, 0)

    def test_maximum(self):
        self.assertEqual(maximum([3, 9, 4]), 9)
        with self.assertRaises(ValueError):
            maximum([])


if __name__ == "__main__":
    unittest.main()