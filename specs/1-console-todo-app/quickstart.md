# Quickstart Guide: Console Todo Application

## Getting Started

This guide will help you set up and run the console-based todo application.

### Prerequisites

- Python 3.13+ installed on your system
- UV package manager (for dependency management as specified in constitution)

### Setup

1. **Clone or create the project structure**:
   ```
   todo-app/
   ├── src/
   │   ├── models/
   │   ├── services/
   │   └── cli/
   ├── tests/
   └── pyproject.toml
   ```

2. **Install dependencies** (if any are needed beyond standard library):
   ```bash
   uv sync
   ```

   Note: This application uses only Python standard library, so no external dependencies are required.

3. **Run the application**:
   ```bash
   python src/cli/main.py
   ```

### Usage

When you run the application, you'll see a menu with the following options:

```
Console Todo Application
========================
1. Add Todo
2. View Todos
3. Complete Todo
4. Delete Todo
5. Exit

Enter your choice (1-5):
```

#### Adding a Todo
1. Select option 1
2. Enter the title for your todo item
3. Optionally enter a description
4. The system will assign a unique ID and add the item to your list

#### Viewing Todos
1. Select option 2
2. All todo items will be displayed with their ID, title, description, and completion status

#### Completing a Todo
1. Select option 3
2. Enter the ID of the todo item you want to mark as complete
3. The system will update the status and confirm the change

#### Deleting a Todo
1. Select option 4
2. Enter the ID of the todo item you want to delete
3. The system will remove the item and confirm the deletion

#### Exiting
1. Select option 5
2. The application will exit (all data will be lost as per in-memory requirement)

### Example Session

```
Console Todo Application
========================
1. Add Todo
2. View Todos
3. Complete Todo
4. Delete Todo
5. Exit

Enter your choice (1-5): 1
Enter todo title: Buy groceries
Enter description (optional): Get milk, bread, eggs
Todo added with ID: 1

Enter your choice (1-5): 1
Enter todo title: Finish report
Todo added with ID: 2

Enter your choice (1-5): 2
ID: 1 | Title: Buy groceries | Description: Get milk, bread, eggs | Status: Pending
ID: 2 | Title: Finish report | Description: (none) | Status: Pending

Enter your choice (1-5): 3
Enter ID of todo to complete: 1
Todo with ID 1 marked as complete

Enter your choice (1-5): 2
ID: 1 | Title: Buy groceries | Description: Get milk, bread, eggs | Status: Complete
ID: 2 | Title: Finish report | Description: (none) | Status: Pending

Enter your choice (1-5): 5
Goodbye!
```

### Troubleshooting

- **Invalid input**: The application handles invalid menu choices and item IDs gracefully, showing error messages without crashing.
- **Empty todo list**: When viewing an empty list, the application will indicate that no todos exist.
- **Non-existent IDs**: Attempting to operate on a non-existent todo ID will result in an error message.