import unittest
from task_manager import TaskManager


class TestTaskManager(unittest.TestCase):
    """Модульные тесты для класса TaskManager."""

    def setUp(self):
        # Создание нового менеджера перед каждым тестом для изоляции состояния
        self.manager = TaskManager()

    def test_empty_manager_initial_state(self):
        # Проверка пустого списка и нулевого прогресса при инициализации
        self.assertEqual(self.manager.get_tasks(), [])
        self.assertEqual(self.manager.get_progress(), 0.0)

    def test_add_task_success(self):
        # Проверка добавления задачи и присвоения последовательных ID
        t1 = self.manager.add_task("Написать тесты", priority=2)
        t2 = self.manager.add_task("Оформить отчёт", priority=3)
        self.assertEqual(t1, 1)
        self.assertEqual(t2, 2)
        self.assertEqual(len(self.manager.get_tasks()), 2)

    def test_add_task_empty_title_raises(self):
        # Проверка исключения при пустом названии задачи
        with self.assertRaises(ValueError):
            self.manager.add_task("   ")

    def test_add_task_invalid_priority_raises(self):
        # Проверка исключения при выходе приоритета за пределы [1, 3]
        with self.assertRaises(ValueError):
            self.manager.add_task("Задача", priority=0)
        with self.assertRaises(ValueError):
            self.manager.add_task("Задача", priority=4)

    def test_complete_task_and_progress(self):
        # Проверка отметки выполнения и расчёта процента прогресса
        t1 = self.manager.add_task("Модуль А")
        self.manager.add_task("Модуль Б")
        self.manager.complete_task(t1)
        self.assertEqual(self.manager.get_progress(), 50.0)

    def test_complete_nonexistent_task_raises(self):
        # Проверка исключения при обращении к несуществующему ID
        with self.assertRaises(KeyError):
            self.manager.complete_task(99)

    def test_filter_tasks_by_status(self):
        # Проверка фильтрации выполненных и активных задач
        t1 = self.manager.add_task("Задача 1")
        self.manager.add_task("Задача 2")
        self.manager.complete_task(t1)
        self.assertEqual(len(self.manager.get_tasks(completed=True)), 1)
        self.assertEqual(len(self.manager.get_tasks(completed=False)), 1)

    def test_remove_task(self):
        # Проверка корректного удаления задачи
        t1 = self.manager.add_task("Временная задача")
        self.manager.remove_task(t1)
        self.assertEqual(self.manager.get_tasks(), [])

    def test_remove_nonexistent_task_raises(self):
        # Проверка исключения при удалении отсутствующей задачи
        with self.assertRaises(KeyError):
            self.manager.remove_task(42)


if __name__ == "__main__":
    unittest.main()
