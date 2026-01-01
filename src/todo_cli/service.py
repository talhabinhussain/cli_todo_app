"""
Business logic layer for the Todo CLI application.
"""
from typing import List, Optional
from .models import TodoList, Todo


class TodoService:
    """
    Service layer that handles all todo-related operations.
    This layer is independent of user input and output formatting.
    """
    def __init__(self):
        self.todo_list = TodoList()

    def add_todo(self, description: str) -> Todo:
        """
        Accept description as input, generate a unique ID,
        and store the new todo as incomplete by default.
        """
        return self.todo_list.add(description)

    def list_todos(self) -> List[Todo]:
        """
        Retrieve all todos from memory and return todo data in a structured format.
        """
        return self.todo_list.get_all()

    def update_todo(self, todo_id: int, new_description: str = None) -> bool:
        """
        Update the description of an existing todo.
        Validate that the todo exists.
        Return a clear success or failure result.
        """
        return self.todo_list.update(todo_id, new_description=new_description)

    def delete_todo(self, todo_id: int) -> bool:
        """
        Remove a todo by its ID.
        Validate that the todo exists.
        Return confirmation of deletion.
        """
        return self.todo_list.delete(todo_id)

    def mark_complete(self, todo_id: int) -> bool:
        """
        Toggle or set the completion status of a todo.
        Validate that the todo exists.
        Return confirmation of the update.
        """
        return self.todo_list.update(todo_id, completed=True)

    def mark_incomplete(self, todo_id: int) -> bool:
        """
        Set the completion status of a todo to incomplete.
        Validate that the todo exists.
        Return confirmation of the update.
        """
        return self.todo_list.update(todo_id, completed=False)

    def get_todo_by_id(self, todo_id: int) -> Optional[Todo]:
        """
        Get a specific todo by its ID.
        """
        return self.todo_list.get_by_id(todo_id)