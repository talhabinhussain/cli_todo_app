# Quickstart Guide: In-Memory Python Console Todo Application

## Prerequisites

- Python 3.13 or newer
- UV package manager

## Setup

1. Clone the repository
2. Navigate to the project directory
3. Install dependencies: `uv sync` (or `uv pip install -r requirements.txt`)

## Running the Application

```bash
python -m todo_cli.main
```

## Available Commands

- `add <description>` - Add a new todo with the given description
- `view` - Display all todos with their IDs and completion status
- `update <id> <new_description>` - Update the description of a todo
- `complete <id>` - Mark a todo as complete
- `delete <id>` - Delete a todo by its ID
- `help` - Show available commands
- `quit` or `exit` - Exit the application

## Example Usage

```
> add Buy groceries
Added todo #1: Buy groceries [Incomplete]

> add Walk the dog
Added todo #2: Walk the dog [Incomplete]

> view
1. [ ] Buy groceries
2. [ ] Walk the dog

> complete 1
Todo #1 marked as complete

> view
1. [x] Buy groceries
2. [ ] Walk the dog

> update 2 Take the dog for a walk
Todo #2 updated: Take the dog for a walk

> delete 2
Todo #2 deleted

> view
1. [x] Buy groceries
```

## Notes

- All data is stored in memory only and will be lost when the application exits
- All commands are case-sensitive
- IDs are auto-generated and sequential
- Invalid commands will show an error message without crashing the application