# tests/test_storage.py

import pytest
from hackathon_2 import storage
from hackathon_2.models import Task

@pytest.fixture(autouse=True)
def clear_tasks():
    """Fixture to clear tasks before each test."""
    storage._tasks.clear()
    storage._next_id = 1


def test_add_task():
    """Tests adding a task."""
    task = storage.add_task("Test Title", "Test Description")
    assert task.id == 1
    assert task.title == "Test Title"
    assert task.description == "Test Description"
    assert not task.completed
    assert storage.get_task(1) == task


def test_get_all_tasks():
    """Tests getting all tasks."""
    storage.add_task("Task 1", "Desc 1")
    storage.add_task("Task 2", "Desc 2")
    tasks = storage.get_all_tasks()
    assert len(tasks) == 2


def test_get_task():
    """Tests getting a single task."""
    storage.add_task("Test Title", "Test Description")
    task = storage.get_task(1)
    assert task is not None
    assert task.id == 1
    assert storage.get_task(2) is None


def test_update_task():
    """Tests updating a task."""
    storage.add_task("Old Title", "Old Description")
    updated_task = storage.update_task(1, "New Title", "New Description")
    assert updated_task is not None
    assert updated_task.title == "New Title"
    assert updated_task.description == "New Description"
    assert storage.update_task(2) is None


def test_delete_task():
    """Tests deleting a task."""
    storage.add_task("Test Title", "Test Description")
    assert storage.delete_task(1)
    assert storage.get_task(1) is None
    assert not storage.delete_task(2)


def test_toggle_task_completion():
    """Tests toggling a task's completion status."""
    storage.add_task("Test Title", "Test Description")
    task = storage.toggle_task_completion(1)
    assert task is not None
    assert task.completed
    task = storage.toggle_task_completion(1)
    assert task is not None
    assert not task.completed
    assert storage.toggle_task_completion(2) is None

