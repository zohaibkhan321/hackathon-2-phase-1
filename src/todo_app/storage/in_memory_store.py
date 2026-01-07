"""
In-memory storage container for todos.
"""

from typing import Dict, List, Optional
from ..models.todo import Todo


class InMemoryStore:
    """
    In-memory storage container for todos.
    """
    def __init__(self):
        """Initialize the in-memory store with an empty todos dictionary and next_id counter."""
        self.todos: Dict[int, Todo] = {}
        self.next_id: int = 1

    def add(self, todo: Todo) -> Todo:
        """
        Add a new todo to the store with an auto-generated ID.

        Args:
            todo: The todo to add (without a valid ID)

        Returns:
            The todo with the assigned ID
        """
        # Create a new todo instance with the assigned ID to avoid validation issues
        new_todo = Todo.create_without_validation(id=self.next_id, description=todo.description, completed=todo.completed)
        self.todos[self.next_id] = new_todo
        self.next_id += 1
        return new_todo

    def get(self, todo_id: int) -> Optional[Todo]:
        """
        Retrieve a todo by its ID.

        Args:
            todo_id: The ID of the todo to retrieve

        Returns:
            The todo if found, None otherwise
        """
        return self.todos.get(todo_id)

    def update(self, todo_id: int, updated_todo: Todo) -> Optional[Todo]:
        """
        Update an existing todo.

        Args:
            todo_id: The ID of the todo to update
            updated_todo: The updated todo object

        Returns:
            The updated todo if successful, None if todo doesn't exist
        """
        if todo_id not in self.todos:
            return None

        # Ensure the ID remains the same
        updated_todo.id = todo_id
        self.todos[todo_id] = updated_todo
        return updated_todo

    def delete(self, todo_id: int) -> bool:
        """
        Remove a todo by its ID.

        Args:
            todo_id: The ID of the todo to delete

        Returns:
            True if the todo was deleted, False if it didn't exist
        """
        if todo_id in self.todos:
            del self.todos[todo_id]
            return True
        return False

    def list_all(self) -> List[Todo]:
        """
        Return all todos in the store.

        Returns:
            A list of all todos
        """
        return list(self.todos.values())

    def clear(self) -> None:
        """
        Remove all todos from the store.
        """
        self.todos.clear()