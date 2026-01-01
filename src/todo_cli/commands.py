"""
Command parsing and routing for the Todo CLI application.
"""
from typing import Optional, Tuple
from .service import TodoService
from .output import OutputFormatter


class CommandHandler:
    """
    Command handler that maps user input to service operations.
    """
    def __init__(self, service: TodoService):
        self.service = service
        self.formatter = OutputFormatter()

    def parse_command(self, user_input: str) -> Tuple[str, list]:
        """
        Parse user input into commands and arguments.
        """
        if not user_input.strip():
            return "invalid", []

        parts = user_input.strip().split()
        if not parts:
            return "invalid", []

        command = parts[0].lower()
        args = parts[1:]

        return command, args

    def handle_command(self, user_input: str) -> Tuple[bool, str]:
        """
        Route valid commands to the appropriate service-layer functions.
        Handle unknown or malformed commands gracefully.
        """
        command, args = self.parse_command(user_input)

        if command == "add":
            return self.handle_add(args)
        elif command in ["list", "view"]:
            return self.handle_list(args)
        elif command == "update":
            return self.handle_update(args)
        elif command in ["complete", "done"]:
            return self.handle_complete(args)
        elif command == "delete":
            return self.handle_delete(args)
        elif command in ["quit", "exit"]:
            return True, "Goodbye!"
        elif command in ["help", "h"]:
            return self.handle_help()
        else:
            return False, self.formatter.format_invalid_command(command)

    def handle_add(self, args: list) -> Tuple[bool, str]:
        """
        Handle the 'add' command to add a new todo.
        """
        if not args:
            return False, "Please provide a description for the todo. Usage: add <description>"

        description = " ".join(args)
        try:
            todo = self.service.add_todo(description)
            return True, self.formatter.format_add_success(todo)
        except ValueError as e:
            return False, self.formatter.format_error(str(e))

    def handle_list(self, args: list) -> Tuple[bool, str]:
        """
        Handle the 'list' command to view all todos.
        """
        todos = self.service.list_todos()
        return True, self.formatter.format_todo_list(todos)

    def handle_update(self, args: list) -> Tuple[bool, str]:
        """
        Handle the 'update' command to update a todo.
        """
        if len(args) < 2:
            return False, "Usage: update <id> <new_description>"

        try:
            todo_id = int(args[0])
        except ValueError:
            return False, self.formatter.format_error(f"Invalid todo ID: '{args[0]}'. Please provide a valid number.")

        new_description = " ".join(args[1:])

        success = self.service.update_todo(todo_id, new_description)
        if success:
            return True, self.formatter.format_update_success(todo_id, new_description)
        else:
            return False, f"Todo with ID {todo_id} not found."

    def handle_complete(self, args: list) -> Tuple[bool, str]:
        """
        Handle the 'complete' command to mark a todo as complete.
        """
        if len(args) != 1:
            return False, "Usage: complete <id>"

        try:
            todo_id = int(args[0])
        except ValueError:
            return False, self.formatter.format_error(f"Invalid todo ID: '{args[0]}'. Please provide a valid number.")

        success = self.service.mark_complete(todo_id)
        if success:
            return True, self.formatter.format_complete_success(todo_id)
        else:
            return False, f"Todo with ID {todo_id} not found."

    def handle_delete(self, args: list) -> Tuple[bool, str]:
        """
        Handle the 'delete' command to delete a todo.
        """
        if len(args) != 1:
            return False, "Usage: delete <id>"

        try:
            todo_id = int(args[0])
        except ValueError:
            return False, self.formatter.format_error(f"Invalid todo ID: '{args[0]}'. Please provide a valid number.")

        success = self.service.delete_todo(todo_id)
        if success:
            return True, self.formatter.format_delete_success(todo_id)
        else:
            return False, f"Todo with ID {todo_id} not found."

    def handle_help(self) -> Tuple[bool, str]:
        """
        Handle the 'help' command to show available commands.
        """
        return True, self.formatter.format_help()