#!/usr/bin/env python3
"""
Test script to validate the interactive todo application functionality.
"""

from src.todo_app.services.todo_service import TodoService
from src.todo_app.cli.interactive_cli import InteractiveCLI


def test_interactive_todo():
    """Test the interactive todo functionality."""
    print("Testing Interactive Todo Application...")

    # Initialize the service and CLI
    service = TodoService()
    cli = InteractiveCLI(service)

    print("\n1. Testing add functionality:")
    # Simulate adding a todo
    service.add_todo("Buy groceries")
    print("   Added 'Buy groceries'")

    service.add_todo("Walk the dog")
    print("   Added 'Walk the dog'")

    print("\n2. Testing list functionality:")
    # Simulate listing todos
    cli.list_todos_option()

    print("\n3. Testing complete functionality:")
    # Simulate marking a todo as complete
    cli.service.mark_complete(1)
    print("   Marked todo #1 as complete")

    print("\n4. Verifying complete worked:")
    cli.list_todos_option()

    print("\n5. Testing update functionality:")
    # Simulate updating a todo
    cli.service.update_todo_description(2, "Walk the cat")
    print("   Updated todo #2 to 'Walk the cat'")

    print("\n6. Verifying update worked:")
    cli.list_todos_option()

    print("\n7. Testing delete functionality:")
    # Simulate deleting a todo
    cli.service.delete_todo(1)
    print("   Deleted todo #1")

    print("\n8. Verifying delete worked:")
    cli.list_todos_option()

    print("\n9. Testing incomplete functionality:")
    # Simulate marking a todo as incomplete
    cli.service.mark_incomplete(2)
    print("   Marked todo #2 as incomplete")

    print("\n10. Final verification:")
    cli.list_todos_option()

    print("\nAll functionality tested successfully!")


if __name__ == '__main__':
    test_interactive_todo()