# tests/test_cli.py

import pytest
from typer.testing import CliRunner
from hackathon_2.cli import app
from hackathon_2 import storage

runner = CliRunner()

@pytest.fixture(autouse=True)
def clear_tasks():
    """Fixture to clear tasks before each test."""
    storage._tasks.clear()
    storage._next_id = 1



def test_add_command():
    """Tests the add command."""
    result = runner.invoke(app, ["add", "Test Title", "Test Description"])
    assert result.exit_code == 0
    assert "Added task 1: 'Test Title'" in result.stdout


def test_list_command():
    """Tests the list command."""
    runner.invoke(app, ["add", "Task 1", "Desc 1"])
    runner.invoke(app, ["add", "Task 2", "Desc 2"])
    result = runner.invoke(app, ["list"])
    assert result.exit_code == 0
    assert "Task 1" in result.stdout
    assert "Task 2" in result.stdout


def test_update_command():
    """Tests the update command."""
    runner.invoke(app, ["add", "Old Title", "Old Description"])
    result = runner.invoke(app, ["update", "1", "--title", "New Title"])
    assert result.exit_code == 0
    assert "Updated task 1: 'New Title'" in result.stdout
    list_result = runner.invoke(app, ["list"])
    assert "New Title" in list_result.stdout


def test_delete_command():
    """Tests the delete command."""
    runner.invoke(app, ["add", "Test Title", "Test Description"])
    result = runner.invoke(app, ["delete", "1"])
    assert result.exit_code == 0
    assert "Deleted task 1" in result.stdout
    list_result = runner.invoke(app, ["list"])
    assert "No tasks found" in list_result.stdout


def test_complete_command():
    """Tests the complete command."""
    runner.invoke(app, ["add", "Test Title", "Test Description"])
    result = runner.invoke(app, ["complete", "1"])
    assert result.exit_code == 0
    assert "Task 1 marked as complete" in result.stdout
    list_result = runner.invoke(app, ["list"])
    assert "Completed" in list_result.stdout

