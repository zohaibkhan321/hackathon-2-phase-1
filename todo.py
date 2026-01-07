#!/usr/bin/env python3
"""
Main entry point for the Interactive Todo CLI application.
"""

from src.todo_app.services.todo_service import TodoService
from src.todo_app.cli.interactive_cli import InteractiveCLI


def main():
    """Main function to initialize and run the interactive todo application."""
    # Initialize the todo service and CLI
    service = TodoService()
    cli = InteractiveCLI(service)

    print("Welcome to the Todo App!")
    print("This is an interactive console application.")

    # Run the main menu loop
    cli.main_menu_loop()


if __name__ == '__main__':
    main()