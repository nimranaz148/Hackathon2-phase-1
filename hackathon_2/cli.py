# hackathon_2/cli.py

import typer
from rich.console import Console
from rich.table import Table

from . import storage
from .models import Task

app = typer.Typer()
console = Console()


@app.callback()
def callback():
    """
    A simple command-line todo application.
    """
    storage.initialize_storage()

@app.command()
def add(title: str, description: str):
    """Adds a new task."""
    task = storage.add_task(title, description)
    console.print(f"Added task {task.id}: '{task.title}'")


@app.command(name="list")
def list_tasks():
    """Lists all tasks."""
    tasks = storage.get_all_tasks()
    if not tasks:
        console.print("No tasks found.")
        return

    table = Table("ID", "Title", "Description", "Status")
    for task in tasks:
        status = "Completed" if task.completed else "Pending"
        table.add_row(str(task.id), task.title, task.description, status)
    console.print(table)


@app.command()
def update(task_id: int, title: str = typer.Option(None, "--title", "-t"), description: str = typer.Option(None, "--description", "-d")):
    """Updates a task."""
    task = storage.update_task(task_id, title, description)
    if task:
        console.print(f"Updated task {task.id}: '{task.title}'")
    else:
        console.print(f"Error: Task with ID {task_id} not found.")


@app.command()
def delete(task_id: int):
    """Deletes a task."""
    if storage.delete_task(task_id):
        console.print(f"Deleted task {task_id}.")
    else:
        console.print(f"Error: Task with ID {task_id} not found.")


@app.command()
def complete(task_id: int):
    """Marks a task as complete."""
    task = storage.toggle_task_completion(task_id)
    if task:
        console.print(f"Task {task.id} marked as complete.")
    else:
        console.print(f"Error: Task with ID {task_id} not found.")







if __name__ == "__main__":
    app()