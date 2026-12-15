
from lib.task_manager import TaskManager


def test_add_task(tmp_path):
    manager = TaskManager(tmp_path / "tasks.json")

    task = manager.add_task("Abdul", "Learn Python")

    assert task["id"] == 1
    assert task["user"] == "Abdul"
    assert task["title"] == "Learn Python"
    assert task["completed"] is False


def test_complete_task(tmp_path):
    manager = TaskManager(tmp_path / "tasks.json")

    task = manager.add_task("Abdul", "Learn Python")

    result = manager.complete_task("Abdul", task["id"])

    assert result is True
    assert manager.tasks[0]["completed"] is True


def test_complete_nonexistent_task(tmp_path):
    manager = TaskManager(tmp_path / "tasks.json")

    result = manager.complete_task("Abdul", 100)

    assert result is False


def test_user_cannot_complete_another_users_task(tmp_path):
    manager = TaskManager(tmp_path / "tasks.json")

    task = manager.add_task("Abdul", "Learn Python")

    result = manager.complete_task("Ahmed", task["id"])

    assert result is False
    assert task["completed"] is False


def test_tasks_persist_after_restarting_manager(tmp_path):
    filename = tmp_path / "tasks.json"

    manager1 = TaskManager(filename)
    manager1.add_task("Abdul", "Learn Python")

    manager2 = TaskManager(filename)

    assert len(manager2.tasks) == 1
    assert manager2.tasks[0]["title"] == "Learn Python"


def test_task_ids_increment(tmp_path):
    manager = TaskManager(tmp_path / "tasks.json")

    first_task = manager.add_task("Abdul", "Learn Python")
    second_task = manager.add_task("Abdul", "Learn Django")

    assert first_task["id"] == 1
    assert second_task["id"] == 2


def test_list_tasks(tmp_path):
    manager = TaskManager(tmp_path / "tasks.json")

    manager.add_task("Abdul", "Learn Python")
    manager.add_task("Ahmed", "Learn Django")

    result = manager.list_tasks("Abdul")

    assert len(result) == 1
    assert result[0]["title"] == "Learn Python"


def test_list_tasks_for_user_with_no_tasks(tmp_path):
    manager = TaskManager(tmp_path / "tasks.json")

    result = manager.list_tasks("Ahmed")

    assert result == []
