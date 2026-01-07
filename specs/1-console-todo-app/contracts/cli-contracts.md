# CLI Contracts: Console Todo App

## Command Interface Specification

### Add Todo Command
**Command**: `python todo.py add "description"`
**Parameters**:
- `add`: Command identifier
- `"description"`: String containing the todo description (required)

**Expected Behavior**:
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

### List Todos Command
**Command**: `python todo.py list`
**Parameters**: None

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

### Complete Todo Command
**Command**: `python todo.py complete ID`
**Parameters**:
- `complete`: Command identifier
- `ID`: Integer ID of the todo to mark as complete (required)

**Expected Behavior**:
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

### Incomplete Todo Command
**Command**: `python todo.py incomplete ID`
**Parameters**:
- `incomplete`: Command identifier
- `ID`: Integer ID of the todo to mark as incomplete (required)

**Expected Behavior**:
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

### Update Todo Command
**Command**: `python todo.py update ID "new description"`
**Parameters**:
- `update`: Command identifier
- `ID`: Integer ID of the todo to update (required)
- `"new description"`: String with the new todo description (required)

**Expected Behavior**:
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

### Delete Todo Command
**Command**: `python todo.py delete ID`
**Parameters**:
- `delete`: Command identifier
- `ID`: Integer ID of the todo to delete (required)

**Expected Behavior**:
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

## Error Handling Standards

All commands should follow these error handling patterns:
- Error messages start with "Error: "
- Specific details about what went wrong
- No stack traces in user-facing output
- Clear guidance on how to fix the issue when possible