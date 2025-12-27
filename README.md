# Console Todo Application

A simple, in-memory console-based todo application built with Python.

## Features

- Add new todo items with titles and optional descriptions
- View all todo items in a formatted list
- Mark todo items as complete
- Delete todo items
- All data stored in memory (no persistent storage)

## Requirements

- Python 3.13 or higher

## Installation

1. Clone the repository
2. Install dependencies: `pip install -e .` (or use the pyproject.toml)

## Usage

Run the application:

```bash
python src/cli/main.py
```

Or if installed as a package:

```bash
todo-app
```

## Functionality

The application provides a menu-driven interface:

1. **Add Todo**: Create a new todo item with a title and optional description
2. **View Todos**: Display all todo items with their ID, title, description, and completion status
3. **Complete Todo**: Mark a todo item as complete by specifying its ID
4. **Delete Todo**: Remove a todo item by specifying its ID
5. **Exit**: Quit the application

## Architecture

The application follows a clean architecture pattern:

- **Models** (`src/models/`): Data models (TodoItem, TodoList)
- **Services** (`src/services/`): Business logic (TodoService)
- **CLI** (`src/cli/`): User interface and console interaction

## Testing

Run the tests:

```bash
python -m pytest
```

Or for specific test types:

```bash
# Unit tests
python -m pytest tests/unit/

# Integration tests
python -m pytest tests/integration/
```

## Design Principles

- **Spec-driven development**: All behavior defined in specifications before implementation
- **No manual coding**: All code generated following specification
- **Simplicity**: Console-first design with clear, simple interface
- **Deterministic behavior**: Identical inputs produce identical outputs
- **Clean structure**: Clear separation between models, services, and CLI interface