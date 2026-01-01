"""
Output formatting for the Todo CLI application.
"""


class OutputFormatter:
    """
    Output formatter responsible for:
    - Formatting todo listings with ID, description, and status
    - Displaying clear confirmation messages for successful operations
    - Displaying consistent and human-readable error messages
    - Ensuring output is clean and readable in the console
    """

    @staticmethod
    def format_todo_list(todos):
        """
        Format todo listings with:
        - ID
        - Description
        - Status indicator (complete / incomplete)
        """
        if not todos:
            return "No todos found."

        todo_list_str = []
        for todo in todos:
            status = "x" if todo.completed else " "
            todo_list_str.append(f"{todo.id}. [{status}] {todo.description}")

        return "\n".join(todo_list_str)

    @staticmethod
    def format_add_success(todo):
        """
        Format success message for add operations.
        """
        status = "Complete" if todo.completed else "Incomplete"
        return f"Added todo #{todo.id}: {todo.description} [{status}]"

    @staticmethod
    def format_update_success(todo_id, new_description):
        """
        Format success message for update operations.
        """
        return f"Todo #{todo_id} updated: {new_description}"

    @staticmethod
    def format_complete_success(todo_id):
        """
        Format success message for complete operations.
        """
        return f"Todo #{todo_id} marked as complete"

    @staticmethod
    def format_delete_success(todo_id):
        """
        Format success message for delete operations.
        """
        return f"Todo #{todo_id} deleted"

    @staticmethod
    def format_error(message):
        """
        Format consistent error messages for invalid operations.
        """
        return f"Error: {message}"

    @staticmethod
    def format_invalid_command(command):
        """
        Format error message for invalid commands.
        """
        return f"Unknown command: '{command}'. Type 'help' for available commands."

    @staticmethod
    def format_help():
        """
        Format help message showing available commands.
        """
        return """
Available commands:
  add <description>     - Add a new todo
  list (or view)        - View all todos
  update <id> <desc>    - Update a todo description
  complete <id>         - Mark a todo as complete
  delete <id>           - Delete a todo
  help (or h)           - Show this help message
  quit (or exit)        - Exit the application
        """.strip()