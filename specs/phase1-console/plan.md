# Phase 1 Technical Plan

This document outlines the technical plan for building a command-line todo application as specified in `specs/phase1-console.md`.

## 1. Project Setup & Scaffolding
*   **Update `pyproject.toml`**: 
    *   Set the project `description` to "A command-line todo application."
    *   Add dependencies: `typer`, `rich`, and `pytest`.
*   **Update `README.md`**:
    *   Add a project description and usage examples.
*   **Create Application Structure**:
    *   `hackathon_2/` package directory.
    *   `hackathon_2/models.py`: For the `Task` data structure.
    *   `hackathon_2/storage.py`: For in-memory task management.
    *   `hackathon_2/cli.py`: For the main CLI application.
    *   `tests/`: Directory for tests.

## 2. Data Modeling (`hackathon_2/models.py`)
*   Define a `Task` dataclass with attributes: `id: int`, `title: str`, `description: str`, `completed: bool`.

## 3. In-Memory Storage Layer (`hackathon_2/storage.py`)
*   Encapsulate all data interactions.
*   Use a private global dictionary (`_tasks`) and an ID counter (`_next_id`).
*   Implement functions for:
    *   `add_task(title, description)`
    *   `get_all_tasks()`
    *   `update_task(task_id, ...)`
    *   `delete_task(task_id)`
    *   `toggle_task_completion(task_id)`

## 4. Command-Line Interface Layer (`hackathon_2/cli.py`)
*   Use `typer` to create a command-based CLI.
*   Implement commands:
    *   `add <title> <description>`
    *   `list`
    *   `update <task_id>`
    *   `delete <task_id>`
    *   `complete <task_id>`
*   Provide user-friendly feedback for each command.

## 5. Testing (`tests/` directory)
*   **Unit Tests (`tests/test_storage.py`)**: Test all functions in the `storage` module.
*   **Integration Tests (`tests/test_cli.py`)**: Test all CLI commands using `typer`'s `CliRunner`.
