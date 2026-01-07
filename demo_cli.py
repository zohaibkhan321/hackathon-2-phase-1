#!/usr/bin/env python3
"""
Demo script to show the CLI functionality in a single execution.
"""

from src.todo_app.services.todo_service import TodoService
from src.todo_app.cli.todo_cli import TodoCLI

def demo_cli():
    print("=== Todo App CLI Demo ===")
    print()

    # Initialize the service and CLI
    service = TodoService()
    cli = TodoCLI(service)

    print("1. Adding a todo item:")
    cli.handle_add("Buy groceries")
    print()

    print("2. Viewing the todo list:")
    cli.handle_list()
    print()

    print("3. Adding another todo:")
    cli.handle_add("Walk the dog")
    print()

    print("4. Viewing the updated list:")
    cli.handle_list()
    print()

    print("5. Marking first todo as complete:")
    cli.handle_complete(1)
    print()

    print("6. Viewing list after marking complete:")
    cli.handle_list()
    print()

    print("=== Demo Complete ===")

if __name__ == '__main__':
    demo_cli()