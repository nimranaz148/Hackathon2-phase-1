# Phase 1 Tasks

This document breaks down the Phase 1 Technical Plan into atomic, testable tasks.

## Section 1: Project Setup & Scaffolding
*   **T-001:** Create `specs/phase1-console/plan.md` to document the technical plan.
    *   *Plan Reference:* Section 1
    *   *Spec Reference:* Section 1, 2, 3
*   **T-002:** Create `specs/phase1-console/tasks.md` to list all implementation tasks.
    *   *Plan Reference:* Section 1
    *   *Spec Reference:* Section 1, 2, 3
*   **T-003:** Update `pyproject.toml` with the project description and add `typer`, `rich`, and `pytest` dependencies.
    *   *Plan Reference:* Section 1
    *   *Spec Reference:* Section 2
*   **T-004:** Populate `README.md` with a project description and usage examples.
    *   *Plan Reference:* Section 1
    *   *Spec Reference:* Section 1
*   **T-005:** Create the `hackathon_2` package directory.
    *   *Plan Reference:* Section 1
*   **T-006:** Create the `tests` directory for test files.
    *   *Plan Reference:* Section 1

## Section 2: Data Modeling & Storage
*   **T-007:** Create `hackathon_2/models.py` and define the `Task` dataclass.
    *   *Plan Reference:* Section 2
    *   *Spec Reference:* Section 2 (User Stories), 3 (Technical Implementation)
*   **T-008:** Create `hackathon_2/storage.py` and implement the in-memory storage variables (`_tasks`, `_next_id`).
    *   *Plan Reference:* Section 3
    *   *Spec Reference:* Section 3 (Storage)
*   **T-009:** In `storage.py`, implement the `add_task` function.
    *   *Plan Reference:* Section 3
    *   *Spec Reference:* Section 2 (Add Task)
*   **T-010:** In `storage.py`, implement `get_all_tasks` and `get_task` functions.
    *   *Plan Reference:* Section 3
    *   *Spec Reference:* Section 2 (View Tasks)
*   **T-011:** In `storage.py`, implement the `update_task` function.
    *   *Plan Reference:* Section 3
    *   *Spec Reference:* Section 2 (Update Task)
*   **T-012:** In `storage.py`, implement the `delete_task` function.
    *   *Plan Reference:* Section 3
    *   *Spec Reference:* Section 2 (Delete Task)
*   **T-013:** In `storage.py`, implement the `toggle_task_completion` function.
    *   *Plan Reference:* Section 3
    *   *Spec Reference:* Section 2 (Mark as Complete)

## Section 3: Command-Line Interface (CLI)
*   **T-014:** Create `hackathon_2/cli.py` and set up the `typer` application.
    *   *Plan Reference:* Section 4
    *   *Spec Reference:* Section 3 (Menu)
*   **T-015:** In `cli.py`, implement the `add` command.
    *   *Plan Reference:* Section 4
    *   *Spec Reference:* Section 2 (Add Task)
*   **T-016:** In `cli.py`, implement the `list` command to display tasks in a table.
    *   *Plan Reference:* Section 4
    *   *Spec Reference:* Section 2 (View Tasks)
*   **T-017:** In `cli.py`, implement the `update` command.
    *   *Plan Reference:* Section 4
    *   *Spec Reference:* Section 2 (Update Task)
*   **T-018:** In `cli.py`, implement the `delete` command.
    *   *Plan Reference:* Section 4
    *   *Spec Reference:* Section 2 (Delete Task)
*   **T-019:** In `cli.py`, implement the `complete` command.
    *   *Plan Reference:* Section 4
    *   *Spec Reference:* Section 2 (Mark as Complete)

## Section 4: Testing
*   **T-020:** Create `tests/test_storage.py` with initial setup.
    *   *Plan Reference:* Section 5
*   **T-021:** In `test_storage.py`, write tests for all functions in the `storage` module (add, get, update, delete, toggle).
    *   *Plan Reference:* Section 5
*   **T-022:** Create `tests/test_cli.py` with initial setup.
    *   *Plan Reference:* Section 5
*   **T-023:** In `test_cli.py`, write tests for all commands in the `cli` module using `CliRunner`.
    *   *Plan Reference:* Section 5
