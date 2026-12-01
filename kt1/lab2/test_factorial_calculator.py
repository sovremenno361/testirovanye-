import unittest
from factorial_calculator import FactorialCalculator


class TestFactorialCalculator(unittest.TestCase):
    """Модульные тесты для класса FactorialCalculator."""

    def test_factorial_base_cases(self):
        # Проверка граничных значений 0! = 1 и 1! = 1
        self.assertEqual(FactorialCalculator.factorial(0), 1)
        self.assertEqual(FactorialCalculator.factorial(1), 1)

    def test_factorial_positive_values(self):
        # Проверка стандартных значений факториала
        self.assertEqual(FactorialCalculator.factorial(5), 120)
        self.assertEqual(FactorialCalculator.factorial(7), 5040)

    def test_factorial_negative_raises(self):
        # Проверка исключения при отрицательном аргументе
        with self.assertRaises(ValueError):
            FactorialCalculator.factorial(-3)

    def test_factorial_invalid_type_raises(self):
        # Проверка исключения при передаче float, str или bool
        with self.assertRaises(TypeError):
            FactorialCalculator.factorial(3.5)
        with self.assertRaises(TypeError):
            FactorialCalculator.factorial("5")
        with self.assertRaises(TypeError):
            FactorialCalculator.factorial(True)

    def test_double_factorial(self):
        # Проверка двойного факториала для четных и нечетных чисел
        self.assertEqual(FactorialCalculator.double_factorial(0), 1)
        self.assertEqual(FactorialCalculator.double_factorial(5), 15)
        self.assertEqual(FactorialCalculator.double_factorial(6), 48)

    def test_permutations_valid(self):
        # Проверка числа размещений A(5, 2) = 20 и A(4, 0) = 1
        self.assertEqual(FactorialCalculator.permutations(5, 2), 20)
        self.assertEqual(FactorialCalculator.permutations(4, 0), 1)

    def test_permutations_k_greater_than_n(self):
        # Проверка исключения, когда k > n
        with self.assertRaises(ValueError):
            FactorialCalculator.permutations(3, 5)


if __name__ == "__main__":
    unittest.main()
