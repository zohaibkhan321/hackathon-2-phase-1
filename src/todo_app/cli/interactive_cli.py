"""
Interactive CLI interface for the Todo application.
"""

from typing import Optional
from ..services.todo_service import TodoService
from ..models.todo import Todo


class InteractiveCLI:
    """
    Interactive CLI interface for the Todo application.
    """
    def __init__(self, service: TodoService):
        """
        Initialize the interactive CLI interface with a todo service.

        Args:
            service: The todo service to use for operations
        """
        self.service = service

    def display_menu(self):
        """
        Display the main menu options.
        """
        print("\n--- Todo App Menu ---")
        print("1. Add Todo")
        print("2. List Todos")
        print("3. Complete Todo")
        print("4. Incomplete Todo")
        print("5. Update Todo")
        print("6. Delete Todo")
        print("7. Exit")
        print("--------------------")

    def get_user_choice(self) -> int:
        """
        Get the user's menu choice.

        Returns:
            The user's choice as an integer
        """
        try:
            choice = int(input("Enter your choice (1-7): "))
            return choice
        except ValueError:
            print("Error: Please enter a valid number.")
            return -1

    def add_todo_option(self):
        """
        Handle the add todo option.
        """
        try:
            description = input("Enter todo description: ")
            todo = self.service.add_todo(description)
            print(f'Added todo #{todo.id}: "{todo.description}"')
        except ValueError as e:
            print(f"Error: {e}")

    def list_todos_option(self):
        """
        Handle the list todos option.
        """
        todos = self.service.get_all_todos()
        if todos:
            print("Todos:")
            for todo in todos:
                status = "[x]" if todo.completed else "[ ]"
                print(f"{todo.id}. {status} {todo.description}")
        else:
            print("No todos found")

    def complete_todo_option(self):
        """
        Handle the complete todo option.
        """
        try:
            todo_id = int(input("Enter todo ID to mark complete: "))
            todo = self.service.mark_complete(todo_id)
            if todo:
                print(f'Todo #{todo.id} marked as complete: "{todo.description}"')
            else:
                print(f'Error: Todo with ID #{todo_id} not found')
        except ValueError:
            print("Error: Please enter a valid ID number.")

    def incomplete_todo_option(self):
        """
        Handle the incomplete todo option.
        """
        try:
            todo_id = int(input("Enter todo ID to mark incomplete: "))
            todo = self.service.mark_incomplete(todo_id)
            if todo:
                print(f'Todo #{todo.id} marked as incomplete: "{todo.description}"')
            else:
                print(f'Error: Todo with ID #{todo_id} not found')
        except ValueError:
            print("Error: Please enter a valid ID number.")

    def update_todo_option(self):
        """
        Handle the update todo option.
        """
        try:
            todo_id = int(input("Enter todo ID to update: "))
            new_description = input("Enter new description: ")

            todo = self.service.update_todo_description(todo_id, new_description)
            if todo:
                print(f'Todo #{todo.id} updated: "{todo.description}"')
            else:
                print(f'Error: Todo with ID #{todo_id} not found')
        except ValueError as e:
            if "Description must be" in str(e):
                print(f"Error: {e}")
            else:
                print("Error: Please enter a valid ID number.")

    def delete_todo_option(self):
        """
        Handle the delete todo option.
        """
        try:
            todo_id = int(input("Enter todo ID to delete: "))
            deleted = self.service.delete_todo(todo_id)
            if deleted:
                print(f'Todo #{todo_id} deleted')
            else:
                print(f'Error: Todo with ID #{todo_id} not found')
        except ValueError:
            print("Error: Please enter a valid ID number.")

    def main_menu_loop(self):
        """
        Run the main menu loop for the interactive CLI.
        """
        while True:
            self.display_menu()
            choice = self.get_user_choice()

            if choice == 1:
                self.add_todo_option()
            elif choice == 2:
                self.list_todos_option()
            elif choice == 3:
                self.complete_todo_option()
            elif choice == 4:
                self.incomplete_todo_option()
            elif choice == 5:
                self.update_todo_option()
            elif choice == 6:
                self.delete_todo_option()
            elif choice == 7:
                print("Exiting Todo App. Goodbye!")
                break
            else:
                print("Error: Please enter a number between 1 and 7.")

            # Pause to let user see the result before showing menu again
            if choice != 7:
                input("\nPress Enter to continue...")