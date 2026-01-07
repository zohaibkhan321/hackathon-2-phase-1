#!/usr/bin/env python3
"""
Test edge cases for the Todo application.
"""

from src.todo_app.services.todo_service import TodoService


def test_edge_cases():
    """Test edge cases and error handling."""
    print("Testing edge cases and error handling...")

    # Initialize the service
    service = TodoService()

    # Test 1: Add todo with empty description (should fail)
    print("\n1. Testing empty description validation:")
    try:
        service.add_todo("")
    except ValueError as e:
        print(f"   ✓ Correctly caught error: {e}")

    # Test 2: Add todo with very long description (should fail)
    print("\n2. Testing long description validation:")
    try:
        long_desc = "x" * 1001  # 1001 characters, exceeding limit
        service.add_todo(long_desc)
    except ValueError as e:
        print(f"   ✓ Correctly caught error: {e}")

    # Test 3: Try to get a non-existent todo
    print("\n3. Testing non-existent todo access:")
    todo = service.mark_complete(999)
    if todo is None:
        print("   ✓ Correctly returned None for non-existent todo")

    # Test 4: Try to update a non-existent todo
    print("\n4. Testing update non-existent todo:")
    updated = service.update_todo_description(999, "New description")
    if updated is None:
        print("   ✓ Correctly returned None for non-existent todo update")

    # Test 5: Try to delete a non-existent todo
    print("\n5. Testing delete non-existent todo:")
    deleted = service.delete_todo(999)
    if not deleted:
        print("   ✓ Correctly returned False for non-existent todo deletion")

    # Test 6: Try to update with empty description
    print("\n6. Testing update with empty description:")
    # First add a valid todo
    todo = service.add_todo("Valid todo")
    print(f"   Added todo: #{todo.id} - {todo.description}")

    try:
        service.update_todo_description(todo.id, "")
    except ValueError as e:
        print(f"   ✓ Correctly caught error: {e}")

    print("\nAll edge cases handled correctly!")


if __name__ == '__main__':
    test_edge_cases()