"""
Data models for the Todo CLI application.
"""
from typing import List, Optional
from dataclasses import dataclass


@dataclass
class Todo:
    """
    Represents a single todo item with a unique identifier, description, and completion status.
    """
    id: int
    description: str
    completed: bool = False

    def __post_init__(self):
        """Validate the todo after initialization."""
        if not self.description or not self.description.strip():
            raise ValueError("Todo description cannot be empty")
        if len(self.description) > 500:
            raise ValueError("Todo description cannot exceed 500 characters")


class TodoList:
    """
    Collection of Todo items stored in memory during runtime.
    """
    def __init__(self):
        self.todos: List[Todo] = []
        self.next_id: int = 1

    def add(self, description: str) -> Todo:
        """
        Insert new Todo with auto-generated ID.
        """
        if not description or not description.strip():
            raise ValueError("Todo description cannot be empty")

        if len(description) > 500:
            raise ValueError("Todo description cannot exceed 500 characters")

        todo = Todo(id=self.next_id, description=description.strip())
        self.todos.append(todo)
        self.next_id += 1
        return todo

    def get_all(self) -> List[Todo]:
        """
        Return all todos in the collection.
        """
        return self.todos.copy()

    def get_by_id(self, todo_id: int) -> Optional[Todo]:
        """
        Return specific todo matching the ID.
        """
        for todo in self.todos:
            if todo.id == todo_id:
                return todo
        return None

    def update(self, todo_id: int, new_description: str = None, completed: bool = None) -> bool:
        """
        Modify existing todo's description or completion status.
        """
        todo = self.get_by_id(todo_id)
        if not todo:
            return False

        if new_description is not None:
            if not new_description or not new_description.strip():
                raise ValueError("Todo description cannot be empty")

            if len(new_description) > 500:
                raise ValueError("Todo description cannot exceed 500 characters")

            todo.description = new_description.strip()

        if completed is not None:
            todo.completed = completed

        return True

    def delete(self, todo_id: int) -> bool:
        """
        Remove specific todo by ID.
        """
        for i, todo in enumerate(self.todos):
            if todo.id == todo_id:
                del self.todos[i]
                return True
        return False