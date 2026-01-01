# Todo CLI Application

A command-line Todo application with in-memory storage.

## Features

- Add new todo items
- View all todo items
- Update todo descriptions
- Delete todo items
- Mark todo items as complete/incomplete

## Installation

This application requires Python 3.13 or newer.

## Usage

Run the application with:
```
uv run todo
```

## Commands

- `add <description>` - Add a new todo
- `list` - View all todos
- `update <id> <new_description>` - Update a todo
- `complete <id>` - Mark a todo as complete
- `delete <id>` - Delete a todo
- `quit` or `exit` - Exit the application