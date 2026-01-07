# Data Model: Console Todo App

## Entities

### Todo
**Description**: Represents a single todo item with an ID, description, and completion status.

**Fields**:
- `id` (int): Unique identifier for the todo item (auto-incrementing)
- `description` (str): The text description of the task to be completed
- `completed` (bool): Status indicating whether the todo is completed (default: False)

**Validation Rules**:
- `id` must be a positive integer
- `description` must not be empty or None
- `description` length must be between 1 and 1000 characters
- `completed` must be a boolean value

**State Transitions**:
- `pending` → `completed`: When user marks todo as complete
- `completed` → `pending`: When user marks todo as incomplete

**Relationships**: None (standalone entity)

## Storage Model

### TodoStore
**Description**: In-memory storage container for todos.

**Structure**:
- `todos` (dict): Dictionary with integer keys (todo IDs) and Todo objects as values
- `next_id` (int): Counter for generating unique IDs for new todos

**Operations**:
- `add(todo)`: Add a new todo to the store
- `get(todo_id)`: Retrieve a todo by its ID
- `update(todo_id, updated_todo)`: Update an existing todo
- `delete(todo_id)`: Remove a todo by its ID
- `list_all()`: Return all todos in the store
- `clear()`: Remove all todos from the store (if needed)

## Data Flow

1. User creates a new todo via CLI
2. CLI validates input and creates Todo object
3. TodoService adds the Todo to TodoStore
4. TodoStore assigns unique ID and stores the object
5. User operations (update, complete, delete) modify the stored Todo objects
6. List operations retrieve and format todos for display