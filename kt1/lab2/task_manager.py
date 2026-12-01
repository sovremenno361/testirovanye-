from typing import Dict, List, Optional


class TaskManager:
    """Класс для управления списком пользовательских задач."""

    def __init__(self):
        """Инициализация пустого хранилища задач и счётчика идентификаторов."""
        self._tasks: Dict[int, Dict[str, object]] = {}
        self._next_id: int = 1

    def add_task(self, title: str, priority: int = 1) -> int:
        """Добавление новой задачи с приоритетом от 1 до 3."""
        if not isinstance(title, str) or not title.strip():
            raise ValueError("Название задачи не может быть пустым")
        if isinstance(priority, bool) or not isinstance(priority, int) or not (1 <= priority <= 3):
            raise ValueError("Приоритет задачи должен быть целым числом от 1 до 3")

        task_id = self._next_id
        self._tasks[task_id] = {
            "id": task_id,
            "title": title.strip(),
            "priority": priority,
            "completed": False,
        }
        self._next_id += 1
        return task_id

    def complete_task(self, task_id: int) -> None:
        """Отметка существующей задачи как выполненной."""
        if task_id not in self._tasks:
            raise KeyError(f"Задача с ID={task_id} не найдена")
        self._tasks[task_id]["completed"] = True

    def remove_task(self, task_id: int) -> None:
        """Удаление задачи по идентификатору."""
        if task_id not in self._tasks:
            raise KeyError(f"Задача с ID={task_id} не найдена")
        del self._tasks[task_id]

    def get_tasks(self, completed: Optional[bool] = None) -> List[Dict[str, object]]:
        """Возврат списка задач с опциональной фильтрацией по статусу."""
        if completed is None:
            return [dict(task) for task in self._tasks.values()]
        return [
            dict(task)
            for task in self._tasks.values()
            if task["completed"] is completed
        ]

    def get_progress(self) -> float:
        """Расчёт доли выполненных задач в процентах."""
        if not self._tasks:
            return 0.0
        done = sum(1 for task in self._tasks.values() if task["completed"])
        return round((done / len(self._tasks)) * 100.0, 2)
