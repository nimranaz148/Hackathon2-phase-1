# Hackathon-2 Todo CLI

A modern command-line todo application built with Python, featuring a rich terminal interface and persistent JSON storage.

## Features

- **Add Tasks** - Create new tasks with title and description
- **List Tasks** - View all tasks in a beautifully formatted table
- **Update Tasks** - Modify task titles and descriptions
- **Delete Tasks** - Remove tasks by ID
- **Mark Complete** - Toggle task completion status
- **Persistent Storage** - Tasks are saved to `tasks.json` automatically
- **Rich Terminal UI** - Colorful output with formatted tables

## Requirements

- Python >= 3.13
- Dependencies managed via `uv` or `pip`

## Installation

### Using uv (Recommended)

```bash
# Install dependencies
uv sync

# Activate virtual environment (if needed)
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

### Using pip

```bash
pip install typer rich pytest
```

## Usage

The application provides several commands for managing your todo list:

### Add a Task

```bash
python -m hackathon_2.cli add "Task Title" "Task Description"
```

### List All Tasks

```bash
python -m hackathon_2.cli list
```

### Update a Task

```bash
# Update title only
python -m hackathon_2.cli update 1 --title "New Title"

# Update description only
python -m hackathon_2.cli update 1 --description "New Description"

# Update both
python -m hackathon_2.cli update 1 -t "New Title" -d "New Description"
```

### Delete a Task

```bash
python -m hackathon_2.cli delete 1
```

### Mark Task as Complete

```bash
python -m hackathon_2.cli complete 1
```

### Get Help

```bash
python -m hackathon_2.cli --help
```

## Project Structure

```
hackathon-2/
├── hackathon_2/           # Main application package
│   ├── cli.py            # Command-line interface using Typer
│   ├── models.py         # Task data model
│   └── storage.py        # JSON persistence layer
├── tests/                 # Test suite
│   ├── conftest.py       # Pytest configuration
│   ├── test_cli.py       # CLI command tests
│   └── test_storage.py   # Storage layer tests
├── specs/                 # Project specifications
│   └── phase1-console/   # Phase 1 specifications
├── tasks.json            # Task data storage (auto-generated)
├── pyproject.toml        # Project configuration
└── README.md             # This file
```

## Architecture

### Components

- **CLI Layer** (`cli.py`) - Handles user input and output using Typer framework
- **Storage Layer** (`storage.py`) - Manages task persistence with JSON
- **Data Model** (`models.py`) - Defines the Task dataclass structure

### Data Flow

1. User executes a command via CLI
2. Typer parses arguments and calls the appropriate handler
3. Handler interacts with storage layer
4. Storage layer loads/updates tasks from/to `tasks.json`
5. Results are displayed using Rich console formatting

### Storage Format

Tasks are stored in `tasks.json` with the following structure:

```json
{
  "1": {
    "id": 1,
    "title": "Task Title",
    "description": "Task Description",
    "completed": false
  }
}
```

## Development

### Running Tests

```bash
# Run all tests
pytest

# Run with verbose output
pytest -v

# Run specific test file
pytest tests/test_cli.py
```

### Code Quality

The project follows Python best practices:
- Type hints for better code clarity
- Dataclasses for immutable data structures
- Separation of concerns (CLI, storage, models)
- Comprehensive test coverage

## Testing

The project includes comprehensive test coverage:

- **CLI Tests** (`test_cli.py`) - Tests for all command-line operations
- **Storage Tests** (`test_storage.py`) - Tests for data persistence layer

Tests use pytest fixtures to ensure clean state between test runs.

## Future Enhancements

This is Phase 1 of the project. Planned enhancements include:

- Task priorities and categories
- Due dates and reminders
- Search and filter capabilities
- Export to different formats
- Multi-user support
- Web interface

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is part of Hackathon-2 and is intended for educational purposes.

## Acknowledgments

Built with:
- [Typer](https://typer.tiangolo.com/) - CLI framework
- [Rich](https://rich.readthedocs.io/) - Terminal formatting
- [Pytest](https://pytest.org/) - Testing framework
