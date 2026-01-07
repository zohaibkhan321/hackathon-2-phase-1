#!/usr/bin/env python3
"""
Quickstart validation for the Todo application.
This script tests the CLI interface to ensure all commands work as specified.
"""

import sys
import io
from contextlib import redirect_stdout, redirect_stderr
from src.todo_app.cli.todo_cli import TodoCLI
from src.todo_app.services.todo_service import TodoService


def capture_output(func, *args):
    """Capture the output of a function that prints to stdout."""
    captured_output = io.StringIO()
    with redirect_stdout(captured_output):
        result = func(*args)
    return captured_output.getvalue().strip(), result


def test_cli_commands():
    """Test all CLI commands to ensure they work as specified in contracts."""
    print("Quickstart validation: Testing CLI commands...")

    # Initialize the service and CLI
    service = TodoService()
    cli = TodoCLI(service)

    # Test 1: Add command
    print("\n1. Testing ADD command:")
    output, _ = capture_output(cli.handle_add, "Buy groceries")
    print(f"   Command: add 'Buy groceries'")
    print(f"   Output: {output}")
    assert "Added todo #1:" in output and "Buy groceries" in output
    print("   ✓ ADD command works correctly")

    # Test 2: Add another command
    output, _ = capture_output(cli.handle_add, "Walk the dog")
    print(f"   Command: add 'Walk the dog'")
    print(f"   Output: {output}")
    assert "Added todo #2:" in output and "Walk the dog" in output
    print("   ✓ ADD command works correctly for second item")

    # Test 3: List command
    print("\n2. Testing LIST command:")
    output, _ = capture_output(cli.handle_list)
    print(f"   Command: list")
    print(f"   Output: {output}")
    assert "Todos:" in output
    assert "[ ] Buy groceries" in output
    assert "[ ] Walk the dog" in output
    print("   ✓ LIST command works correctly")

    # Test 4: Complete command
    print("\n3. Testing COMPLETE command:")
    output, _ = capture_output(cli.handle_complete, 1)
    print(f"   Command: complete 1")
    print(f"   Output: {output}")
    assert "Todo #1 marked as complete:" in output
    assert "Buy groceries" in output
    print("   ✓ COMPLETE command works correctly")

    # Test 5: Verify complete worked with list
    print("\n4. Verifying COMPLETE with LIST:")
    output, _ = capture_output(cli.handle_list)
    print(f"   Command: list (after complete)")
    print(f"   Output: {output}")
    assert "[x] Buy groceries" in output  # Should be marked as complete
    assert "[ ] Walk the dog" in output    # Should still be pending
    print("   ✓ Status change verified")

    # Test 6: Incomplete command
    print("\n5. Testing INCOMPLETE command:")
    output, _ = capture_output(cli.handle_incomplete, 1)
    print(f"   Command: incomplete 1")
    print(f"   Output: {output}")
    assert "Todo #1 marked as incomplete:" in output
    print("   ✓ INCOMPLETE command works correctly")

    # Test 7: Update command
    print("\n6. Testing UPDATE command:")
    output, _ = capture_output(cli.handle_update, 2, "Walk the cat")
    print(f"   Command: update 2 'Walk the cat'")
    print(f"   Output: {output}")
    assert "Todo #2 updated:" in output
    assert "Walk the cat" in output
    print("   ✓ UPDATE command works correctly")

    # Test 8: Verify update worked with list
    print("\n7. Verifying UPDATE with LIST:")
    output, _ = capture_output(cli.handle_list)
    print(f"   Command: list (after update)")
    print(f"   Output: {output}")
    assert "Walk the cat" in output  # Should show updated text
    print("   ✓ Update change verified")

    # Test 9: Delete command
    print("\n8. Testing DELETE command:")
    output, _ = capture_output(cli.handle_delete, 1)
    print(f"   Command: delete 1")
    print(f"   Output: {output}")
    assert "Todo #1 deleted" in output
    print("   ✓ DELETE command works correctly")

    # Test 10: Verify delete worked with list
    print("\n9. Verifying DELETE with LIST:")
    output, _ = capture_output(cli.handle_list)
    print(f"   Command: list (after delete)")
    print(f"   Output: {output}")
    assert "Buy groceries" not in output  # Should be gone
    assert "Walk the cat" in output       # Should still be there
    assert "2." in output                 # Should show todo #2 in the list
    print("   ✓ Delete change verified")

    # Test 11: Error handling - invalid ID
    print("\n10. Testing error handling for invalid ID:")
    output, _ = capture_output(cli.handle_complete, 999)
    print(f"   Command: complete 999 (non-existent)")
    print(f"   Output: {output}")
    assert "Error: Todo with ID #999 not found" in output
    print("   ✓ Error handling works correctly")

    # Test 12: Error handling - empty description
    print("\n11. Testing error handling for empty description:")
    output, _ = capture_output(cli.handle_add, "")
    print(f"   Command: add '' (empty)")
    print(f"   Output: {output}")
    assert "Error:" in output
    print("   ✓ Empty description validation works correctly")

    print("\n✓ All CLI commands validated successfully!")
    print("✓ Contract specifications are met!")
    print("✓ Error handling works as expected!")


if __name__ == '__main__':
    test_cli_commands()