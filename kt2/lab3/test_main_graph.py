import io
import unittest
from unittest.mock import patch
import main


class TestGraphCoverageArrayStats(unittest.TestCase):
    """Тестовые случаи для полного покрытия графа потока управления main.py."""

    def _run_app(self, lines):
        """Запуск process_array() с подменой stdin и захватом stdout и кода возврата."""
        fake_in = io.StringIO("\n".join(lines) + "\n")
        fake_out = io.StringIO()
        code = 0
        with patch("sys.stdin", fake_in), patch("sys.stdout", fake_out):
            try:
                main.process_array()
            except SystemExit as exc:
                code = exc.code if isinstance(exc.code, int) else 1
        return code, fake_out.getvalue()

    def test_tc1_non_numeric_n(self):
        """TC-1 (Путь [1, 8, 9]): нечисловое значение N -> ValueError -> Ошибка ввода."""
        code, out = self._run_app(["abc"])
        self.assertEqual(code, 1)
        self.assertIn("Ошибка ввода", out)

    def test_tc2_n_below_min_bound(self):
        """TC-2 (Путь [1, 2, 8, 9]): нижняя граница N = 0 -> Ошибка ввода."""
        code, out = self._run_app(["0"])
        self.assertEqual(code, 1)
        self.assertIn("Ошибка ввода", out)

    def test_tc3_n_above_max_bound(self):
        """TC-3 (Путь [1, 2, 8, 9]): верхняя граница N = 101 -> Ошибка ввода."""
        code, out = self._run_app(["101"])
        self.assertEqual(code, 1)
        self.assertIn("Ошибка ввода", out)

    def test_tc4_non_numeric_element(self):
        """TC-4 (Путь [1, 2, 3, 8, 9]): буква среди элементов массива -> Ошибка ввода."""
        code, out = self._run_app(["3", "10 x 5"])
        self.assertEqual(code, 1)
        self.assertIn("Ошибка ввода", out)

    def test_tc5_elements_count_mismatch(self):
        """TC-5 (Путь [1, 2, 3, 4, 8, 9]): число элементов не равно N -> Ошибка ввода."""
        code, out = self._run_app(["4", "1 2 3"])
        self.assertEqual(code, 1)
        self.assertIn("Ошибка ввода", out)

    def test_tc6_positive_array(self):
        """TC-6 (Путь [1, 2, 3, 4, 5, 6, 9]): все элементы положительные (10, 25, 40)."""
        code, out = self._run_app(["3", "10 25 40"])
        self.assertEqual(code, 0)
        self.assertIn("Минимальный элемент: 10", out)
        self.assertIn("Среднее арифметическое: 25.00", out)
        self.assertIn("Количество положительных элементов: 3", out)

    def test_tc7_mixed_array_fraction_avg(self):
        """TC-7 (Путь [1, 2, 3, 4, 5, 6, 9]): смешанные числа и дробное среднее."""
        code, out = self._run_app(["3", "-2 1 6"])
        self.assertEqual(code, 0)
        self.assertIn("Минимальный элемент: -2", out)
        self.assertIn("Среднее арифметическое: 1.67", out)
        self.assertIn("Количество положительных элементов: 2", out)

    def test_tc8_no_positive_elements(self):
        """TC-8 (Путь [1, 2, 3, 4, 5, 7, 9]): отрицательные числа и ноль (-8, -3, 0)."""
        code, out = self._run_app(["3", "-8 -3 0"])
        self.assertEqual(code, 0)
        self.assertIn("Минимальный элемент: -8", out)
        self.assertIn("Среднее арифметическое: -3.67", out)
        self.assertIn("Положительных элементов нет", out)

    def test_tc9_single_element_boundary(self):
        """TC-9 (Путь [1, 2, 3, 4, 5, 6, 9]): граничное значение N = 1 (элемент 7)."""
        code, out = self._run_app(["1", "7"])
        self.assertEqual(code, 0)
        self.assertIn("Минимальный элемент: 7", out)
        self.assertIn("Среднее арифметическое: 7.00", out)
        self.assertIn("Количество положительных элементов: 1", out)


if __name__ == "__main__":
    unittest.main(verbosity=2)
