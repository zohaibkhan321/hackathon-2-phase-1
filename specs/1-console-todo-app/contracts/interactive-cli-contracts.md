# Interactive CLI Contracts: Console Todo App

## Menu Interface Specification

### Main Menu
**Display**: Shows the main menu with numbered options
**Options**:
1. Add Todo
2. List Todos
3. Complete Todo
4. Incomplete Todo
5. Update Todo
6. Delete Todo
7. Exit

### Add Todo Option (Option 1)
**Prompt**: "Enter todo description: "
**Expected Behavior**:
- Prompts user for todo description
- Creates a new todo with the provided description
- Assigns a unique auto-incrementing ID
- Sets completion status to False (pending)
- Displays confirmation with the new todo's ID

**Success Response**:
```
Added todo #ID: "description"
```

**Error Responses**:
- Empty description: `Error: Todo description cannot be empty`
- Other errors: `Error: [specific error message]`

### List Todos Option (Option 2)
**Expected Behavior**:
- Retrieves all todos from in-memory storage
- Displays todos with their ID, description, and completion status
- Shows appropriate message if no todos exist

**Success Response**:
```
Todos:
1. [ ] Buy groceries
2. [x] Complete project
3. [ ] Schedule meeting
```
(Where [ ] = pending, [x] = completed)

**Error Responses**:
- No todos: `No todos found`

### Complete Todo Option (Option 3)
**Prompt**: "Enter todo ID to mark complete: "
**Expected Behavior**:
- Prompts user for todo ID
- Finds the todo with the specified ID
- Updates its completion status to True
- Displays confirmation

**Success Response**:
```
Todo #ID marked as complete: "description"
```

**Error Responses**:
- Invalid ID: `Error: Todo with ID #ID not found`
- Other errors: `Error: [specific error message]`

### Incomplete Todo Option (Option 4)
**Prompt**: "Enter todo ID to mark incomplete: "
**Expected Behavior**:
- Prompts user for todo ID
- Finds the todo with the specified ID
- Updates its completion status to False
- Displays confirmation

**Success Response**:
```
Todo #ID marked as incomplete: "description"
```

**Error Responses**:
- Invalid ID: `Error: Todo with ID #ID not found`
- Other errors: `Error: [specific error message]`

### Update Todo Option (Option 5)
**Prompts**:
1. "Enter todo ID to update: "
2. "Enter new description: "
**Expected Behavior**:
- Prompts user for todo ID
- Prompts user for new description
- Finds the todo with the specified ID
- Updates its description to the new value
- Displays confirmation

**Success Response**:
```
Todo #ID updated: "new description"
```

**Error Responses**:
- Invalid ID: `Error: Todo with ID #ID not found`
- Empty description: `Error: Todo description cannot be empty`
- Other errors: `Error: [specific error message]`

### Delete Todo Option (Option 6)
**Prompt**: "Enter todo ID to delete: "
**Expected Behavior**:
- Prompts user for todo ID
- Finds the todo with the specified ID
- Removes it from storage
- Displays confirmation

**Success Response**:
```
Todo #ID deleted: "description"
```

**Error Responses**:
- Invalid ID: `Error: Todo with ID #ID not found`
- Other errors: `Error: [specific error message]`

### Exit Option (Option 7)
**Expected Behavior**:
- Terminates the application gracefully
- No data is saved (in-memory only)

## Error Handling Standards

All commands should follow these error handling patterns:
- Error messages start with "Error: "
- Specific details about what went wrong
- No stack traces in user-facing output
- Clear guidance on how to fix the issue when possible
- Return to main menu after displaying error