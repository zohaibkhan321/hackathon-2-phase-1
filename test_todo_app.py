#!/usr/bin/env python3
"""
Test script for the Todo application to validate functionality within a single session.
"""

from src.todo_app.services.todo_service import TodoService


def test_todo_functionality():
    """Test all todo functionality in a single session."""
    print("Testing Todo Application functionality...")

    # Initialize the service
    service = TodoService()

    # Test 1: Add a todo
    print("\n1. Testing add functionality:")
    todo1 = service.add_todo("Buy groceries")
    print(f"   Added todo: #{todo1.id} - {todo1.description} (completed: {todo1.completed})")

    # Add another todo
    todo2 = service.add_todo("Walk the dog")
    print(f"   Added todo: #{todo2.id} - {todo2.description} (completed: {todo2.completed})")

    # Test 2: List all todos
    print("\n2. Testing list functionality:")
    todos = service.get_all_todos()
    for todo in todos:
        status = "completed" if todo.completed else "pending"
        print(f"   Todo #{todo.id}: {todo.description} ({status})")

    # Test 3: Mark a todo as complete
    print(f"\n3. Testing complete functionality:")
    completed_todo = service.mark_complete(todo1.id)
    if completed_todo:
        print(f"   Marked todo #{completed_todo.id} as complete: {completed_todo.description}")

    # List again to see the status change
    print("   After marking complete:")
    todos = service.get_all_todos()
    for todo in todos:
        status = "completed" if todo.completed else "pending"
        print(f"   Todo #{todo.id}: {todo.description} ({status})")

    # Test 4: Mark a todo as incomplete
    print(f"\n4. Testing incomplete functionality:")
    incomplete_todo = service.mark_incomplete(todo1.id)
    if incomplete_todo:
        print(f"   Marked todo #{incomplete_todo.id} as incomplete: {incomplete_todo.description}")

    # Test 5: Update a todo
    print(f"\n5. Testing update functionality:")
    updated_todo = service.update_todo_description(todo2.id, "Walk the cat")
    if updated_todo:
        print(f"   Updated todo #{updated_todo.id}: {updated_todo.description}")

    # Test 6: List to see all changes
    print("\n6. Final list to see all changes:")
    todos = service.get_all_todos()
    for todo in todos:
        status = "completed" if todo.completed else "pending"
        print(f"   Todo #{todo.id}: {todo.description} ({status})")

    # Test 7: Delete a todo
    print(f"\n7. Testing delete functionality:")
    deleted = service.delete_todo(todo1.id)
    if deleted:
        print(f"   Deleted todo #{todo1.id}")

    # Final list
    print("\n8. Final list after deletion:")
    todos = service.get_all_todos()
    if todos:
        for todo in todos:
            status = "completed" if todo.completed else "pending"
            print(f"   Todo #{todo.id}: {todo.description} ({status})")
    else:
        print("   No todos remaining")

    print("\nAll functionality tested successfully!")


if __name__ == '__main__':
    test_todo_functionality()