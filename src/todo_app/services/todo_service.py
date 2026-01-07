"""
Todo service containing core business logic operations.
"""

from typing import List, Optional
from ..models.todo import Todo
from ..storage.in_memory_store import InMemoryStore


class TodoService:
    """
    Service class containing core business logic for todo operations.
    """
    def __init__(self):
        """Initialize the service with an in-memory store."""
        self.store = InMemoryStore()

    def add_todo(self, description: str) -> Todo:
        """
        Add a new todo with the given description.

        Args:
            description: The description of the new todo

        Returns:
            The newly created todo with assigned ID and pending status
        """
        # Validate description using the Todo model's validation
        Todo.validate_description(description)

        # Create a temporary todo with validation bypass for internal use
        temp_todo = Todo.create_without_validation(id=0, description=description, completed=False)

        # The store will assign the actual ID and return a properly validated Todo
        return self.store.add(temp_todo)

    def get_all_todos(self) -> List[Todo]:
        """
        Get all todos.

        Returns:
            A list of all todos
        """
        return self.store.list_all()

    def mark_complete(self, todo_id: int) -> Optional[Todo]:
        """
        Mark a todo as complete.

        Args:
            todo_id: The ID of the todo to mark as complete

        Returns:
            The updated todo if successful, None if todo doesn't exist
        """
        todo = self.store.get(todo_id)
        if todo is None:
            return None

        # Update the completion status
        updated_todo = Todo.create_without_validation(id=todo.id, description=todo.description, completed=True)
        return self.store.update(todo_id, updated_todo)

    def mark_incomplete(self, todo_id: int) -> Optional[Todo]:
        """
        Mark a todo as incomplete.

        Args:
            todo_id: The ID of the todo to mark as incomplete

        Returns:
            The updated todo if successful, None if todo doesn't exist
        """
        todo = self.store.get(todo_id)
        if todo is None:
            return None

        # Update the completion status
        updated_todo = Todo.create_without_validation(id=todo.id, description=todo.description, completed=False)
        return self.store.update(todo_id, updated_todo)

    def update_todo_description(self, todo_id: int, new_description: str) -> Optional[Todo]:
        """
        Update the description of an existing todo.

        Args:
            todo_id: The ID of the todo to update
            new_description: The new description for the todo

        Returns:
            The updated todo if successful, None if todo doesn't exist
        """
        # Validate new description using the Todo model's validation
        Todo.validate_description(new_description)

        todo = self.store.get(todo_id)
        if todo is None:
            return None

        # Update the todo with the new description
        updated_todo = Todo.create_without_validation(id=todo.id, description=new_description, completed=todo.completed)
        return self.store.update(todo_id, updated_todo)

    def delete_todo(self, todo_id: int) -> bool:
        """
        Delete a todo by its ID.

        Args:
            todo_id: The ID of the todo to delete

        Returns:
            True if the todo was deleted, False if it didn't exist
        """
        return self.store.delete(todo_id)