# Todo CLI API Contract

## Overview
This contract defines the interface for the console todo application, specifying the commands and expected behaviors.

## Commands

### Add Todo
- **Command**: `add <description>`
- **Parameters**:
  - `description` (string): The description of the todo item
- **Returns**: Success message with assigned ID
- **Errors**:
  - If description is empty: Error message and no todo created

### View Todos
- **Command**: `view`
- **Parameters**: None
- **Returns**: List of all todos with ID, status, and description
- **Errors**: None (shows "No todos found" if empty)

### Update Todo
- **Command**: `update <id> <new_description>`
- **Parameters**:
  - `id` (integer): The ID of the todo to update
  - `new_description` (string): The new description
- **Returns**: Success message confirming update
- **Errors**:
  - If ID doesn't exist: Error message
  - If new description is empty: Error message

### Complete Todo
- **Command**: `complete <id>`
- **Parameters**:
  - `id` (integer): The ID of the todo to mark complete
- **Returns**: Success message confirming completion
- **Errors**:
  - If ID doesn't exist: Error message

### Delete Todo
- **Command**: `delete <id>`
- **Parameters**:
  - `id` (integer): The ID of the todo to delete
- **Returns**: Success message confirming deletion
- **Errors**:
  - If ID doesn't exist: Error message

### Help
- **Command**: `help`
- **Parameters**: None
- **Returns**: List of available commands with descriptions

### Quit
- **Command**: `quit` or `exit`
- **Parameters**: None
- **Returns**: Exit confirmation