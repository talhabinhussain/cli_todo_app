# CLI Todo Application Development Guidelines
Auto-generated from all feature plans. Last updated: 2025-12-29

## Active Technologies

- Python 3.13+
- UV package manager
- Standard library only (no external dependencies)

## Project Structure

```text
src/
└── todo_cli/
    ├── __init__.py
    ├── main.py          # Application entry point
    ├── models.py        # Data models (Todo)
    ├── service.py       # Business logic
    ├── commands.py      # Command parsing & routing
    └── output.py        # Console output formatting

pyproject.toml
README.md
```

## Commands

- `python -m todo_cli.main` - Run the todo application
- `uv sync` - Install dependencies

## Code Style

- Use type hints for all function parameters and return values
- Follow Pythonic conventions
- Functions should do one thing and be small and focused
- Use clear and descriptive naming
- Avoid unnecessary abstraction
- Prefer clarity over cleverness

## Recent Changes

- In-Memory Python Console Todo Application: Added core functionality for managing todos via command line with add, view, update, delete, and complete operations

<!-- MANUAL ADDITIONS START -->
<!-- MANUAL ADDITIONS END -->