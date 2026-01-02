# hackathon_2/storage.py
import json
from pathlib import Path
from typing import Dict, List, Optional
from .models import Task

_tasks: Dict[int, Task] = {}
_next_id: int = 1
_data_file: Path = Path("tasks.json")


def _load_tasks():
    """Loads tasks from the JSON file."""
    global _tasks, _next_id
    if _data_file.exists():
        with open(_data_file, "r") as f:
            content = f.read()
            if content:  # Check if the file is not empty
                tasks_data = json.loads(content)
                _tasks = {int(k): Task(**v) for k, v in tasks_data.items()}
                if _tasks:
                    _next_id = max(_tasks.keys()) + 1
            else:
                _tasks = {}
                _next_id = 1

def _save_tasks():
    """Saves tasks to the JSON file."""
    with open(_data_file, "w") as f:
        # Pydantic methods (.dict() ya .model_dump()) use karne ke bajaye 
        # manually dictionary banayein jo 100% kaam karegi
        tasks_as_dicts = {}
        for task_id, task_obj in _tasks.items():
            tasks_as_dicts[str(task_id)] = {
                "id": task_obj.id,
                "title": task_obj.title,
                "description": task_obj.description,
                "completed": task_obj.completed
            }
        json.dump(tasks_as_dicts, f, indent=4)


def initialize_storage():
    """Initializes the storage by loading tasks from the file."""
    _load_tasks()


def add_task(title: str, description: str) -> Task:
    """Adds a new task to the in-memory storage.

    Args:
        title: The title of the task.
        description: The description of the task.

    Returns:
        The newly created task.
    """
    global _next_id
    task = Task(id=_next_id, title=title, description=description)
    _tasks[task.id] = task
    _next_id += 1
    _save_tasks()
    return task


def get_all_tasks() -> List[Task]:
    """Returns a list of all tasks.

    Returns:
        A list of all tasks.
    """
    return list(_tasks.values())


def get_task(task_id: int) -> Optional[Task]:
    """Gets a single task by its ID.

    Args:
        task_id: The ID of the task to retrieve.

    Returns:
        The task if found, otherwise None.
    """
    return _tasks.get(task_id)


def update_task(task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> Optional[Task]:
    """Updates a task's title and/or description.

    Args:
        task_id: The ID of the task to update.
        title: The new title of the task.
        description: The new description of the task.

    Returns:
        The updated task if found, otherwise None.
    """
    task = get_task(task_id)
    if task:
        if title is not None:
            task.title = title
        if description is not None:
            task.description = description
        _save_tasks()
    return task


def delete_task(task_id: int) -> bool:
    """Deletes a task by its ID.

    Args:
        task_id: The ID of the task to delete.

    Returns:
        True if the task was deleted, otherwise False.
    """
    if task_id in _tasks:
        del _tasks[task_id]
        _save_tasks()
        return True
    return False


def toggle_task_completion(task_id: int) -> Optional[Task]:
    """Toggles the completion status of a task.

    Args:
        task_id: The ID of the task to toggle.

    Returns:
        The updated task if found, otherwise None.
    """
    task = get_task(task_id)
    if task:
        task.completed = not task.completed
        _save_tasks()
    return task