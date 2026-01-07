"""
CLI interface for the Todo application.
"""

from typing import Optional
from ..services.todo_service import TodoService
from ..models.todo import Todo


class TodoCLI:
    """
    CLI interface for the Todo application.
    """
    def __init__(self, service: TodoService):
        """
        Initialize the CLI interface with a todo service.

        Args:
            service: The todo service to use for operations
        """
        self.service = service

    def handle_add(self, description: str) -> None:
        """
        Handle the add command.

        Args:
            description: The description of the new todo
        """
        try:
            todo = self.service.add_todo(description)
            print(f'Added todo #{todo.id}: "{todo.description}"')
        except ValueError as e:
            print(f"Error: {e}")

    def handle_list(self) -> None:
        """
        Handle the list command.
        """
        todos = self.service.get_all_todos()
        if todos:
            print("Todos:")
            for todo in todos:
                status = "[x]" if todo.completed else "[ ]"
                print(f"{todo.id}. {status} {todo.description}")
        else:
            print("No todos found")

    def handle_complete(self, todo_id: int) -> None:
        """
        Handle the complete command.

        Args:
            todo_id: The ID of the todo to mark as complete
        """
        todo = self.service.mark_complete(todo_id)
        if todo:
            print(f'Todo #{todo.id} marked as complete: "{todo.description}"')
        else:
            print(f'Error: Todo with ID #{todo_id} not found')

    def handle_incomplete(self, todo_id: int) -> None:
        """
        Handle the incomplete command.

        Args:
            todo_id: The ID of the todo to mark as incomplete
        """
        todo = self.service.mark_incomplete(todo_id)
        if todo:
            print(f'Todo #{todo.id} marked as incomplete: "{todo.description}"')
        else:
            print(f'Error: Todo with ID #{todo_id} not found')

    def handle_update(self, todo_id: int, description: str) -> None:
        """
        Handle the update command.

        Args:
            todo_id: The ID of the todo to update
            description: The new description for the todo
        """
        try:
            todo = self.service.update_todo_description(todo_id, description)
            if todo:
                print(f'Todo #{todo.id} updated: "{todo.description}"')
            else:
                print(f'Error: Todo with ID #{todo_id} not found')
        except ValueError as e:
            print(f"Error: {e}")

    def handle_delete(self, todo_id: int) -> None:
        """
        Handle the delete command.

        Args:
            todo_id: The ID of the todo to delete
        """
        deleted = self.service.delete_todo(todo_id)
        if deleted:
            print(f'Todo #{todo_id} deleted')
        else:
            print(f'Error: Todo with ID #{todo_id} not found')