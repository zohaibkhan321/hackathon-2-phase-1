# Quickstart Guide: Interactive Console Todo App

## Prerequisites
- Python 3.13 or higher
- UV package manager (optional, for dependency management)

## Installation
1. Clone or create the project directory
2. Ensure Python 3.13+ is installed and accessible from command line
3. Navigate to the project directory

## Running the Application
Execute the main application file from the command line:

```bash
python todo.py
```

This will start the interactive menu-driven application.

## Interactive Menu Usage

### Main Menu Options
The application will present a menu with the following options:
1. Add Todo
2. List Todos
3. Complete Todo
4. Incomplete Todo
5. Update Todo
6. Delete Todo
7. Exit

### Example Usage Flow
1. Select option 1 to add a new todo: `1`
2. Enter the todo description when prompted: `Buy groceries`
3. Select option 2 to list todos: `2`
4. Select option 3 to mark a todo as complete: `3`
5. Enter the todo ID when prompted: `1`
6. Select option 7 to exit: `7`

## Expected Output Examples

### Adding a todo:
```
Enter todo description: Buy groceries
Added todo #1: "Buy groceries"
```

### Listing todos:
```
Todos:
1. [ ] Buy groceries
2. [x] Complete project
3. [ ] Schedule meeting
```

### Marking complete:
```
Enter todo ID to mark complete: 1
Todo #1 marked as complete: "Buy groceries"
```

## Troubleshooting

### Common Issues:
- **Invalid input**: Ensure you enter valid menu numbers (1-7)
- **Invalid ID error**: Make sure the ID exists by using the list option first
- **Empty description error**: Ensure all descriptions are non-empty strings

## Architecture Overview
- **Models**: `src/todo_app/models/todo.py` - Defines the Todo data structure
- **Services**: `src/todo_app/services/todo_service.py` - Contains business logic
- **Storage**: `src/todo_app/storage/in_memory_store.py` - Handles in-memory data storage
- **CLI**: `src/todo_app/cli/interactive_cli.py` - Manages interactive menu interface
- **Main**: `todo.py` - Application entry point