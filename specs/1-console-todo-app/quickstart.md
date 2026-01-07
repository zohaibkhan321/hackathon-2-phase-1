# Quickstart Guide: Console Todo App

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
python todo.py --help
```

This will show available commands and usage information.

## Basic Usage Examples

### Add a new todo
```bash
python todo.py add "Buy groceries"
```

### List all todos
```bash
python todo.py list
```

### Mark a todo as complete
```bash
python todo.py complete 1
```

### Mark a todo as incomplete
```bash
python todo.py incomplete 1
```

### Update a todo description
```bash
python todo.py update 1 "Buy groceries and cook dinner"
```

### Delete a todo
```bash
python todo.py delete 1
```

## Expected Output Examples

### Adding a todo:
```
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
Todo #1 marked as complete: "Buy groceries"
```

## Troubleshooting

### Common Issues:
- **Command not found**: Ensure you're running `python todo.py` from the correct directory
- **Invalid ID error**: Make sure the ID exists by running `list` first
- **Empty description error**: Ensure all descriptions are non-empty strings

## Architecture Overview
- **Models**: `src/todo_app/models/todo.py` - Defines the Todo data structure
- **Services**: `src/todo_app/services/todo_service.py` - Contains business logic
- **Storage**: `src/todo_app/storage/in_memory_store.py` - Handles in-memory data storage
- **CLI**: `src/todo_app/cli/todo_cli.py` - Manages command-line interface
- **Main**: `todo.py` - Application entry point