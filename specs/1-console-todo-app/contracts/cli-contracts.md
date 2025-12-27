# CLI Interface Contract: Console Todo Application

## Purpose
This document defines the interface contracts between the CLI layer and the service layer of the console todo application.

## CLI to Service Contracts

### 1. Add Todo Item
**Method**: `todo_service.add_todo(title: str, description: str = "") -> int`
**Input**:
- `title` (required): Non-empty string representing the todo title
- `description` (optional): String representing additional details about the todo
**Output**: Integer ID of the newly created todo item
**Errors**:
- If title is empty: throws validation error with message "Title cannot be empty"

### 2. Get All Todo Items
**Method**: `todo_service.get_all_todos() -> List[TodoItem]`
**Input**: None
**Output**: List of all TodoItem objects in the system
**Errors**: None

### 3. Get Todo Item by ID
**Method**: `todo_service.get_todo_by_id(todo_id: int) -> Optional[TodoItem]`
**Input**: Integer ID of the requested todo item
**Output**: TodoItem object if found, None if not found
**Errors**: None (returns None for invalid IDs)

### 4. Complete Todo Item
**Method**: `todo_service.complete_todo(todo_id: int) -> bool`
**Input**: Integer ID of the todo item to mark as complete
**Output**: Boolean indicating success (true) or failure (false) if ID doesn't exist
**Errors**: None (returns false for invalid IDs)

### 5. Delete Todo Item
**Method**: `todo_service.delete_todo(todo_id: int) -> bool`
**Input**: Integer ID of the todo item to delete
**Output**: Boolean indicating success (true) or failure (false) if ID doesn't exist
**Errors**: None (returns false for invalid IDs)

## Data Contract: TodoItem

```python
class TodoItem:
    id: int          # Unique identifier
    title: str       # Non-empty title
    description: str # Optional description (may be empty)
    completed: bool  # Completion status
```

## CLI Input/Output Contracts

### Menu Display
**Input**: None
**Output**: Formatted menu with numbered options and clear prompts

### User Input Validation
**Contract**: All user inputs must be validated before calling service methods
- Menu selections: Must be integers within valid range
- Todo IDs: Must be positive integers
- Titles: Must not be empty after stripping whitespace

### Error Messages
**Contract**: All error messages must be user-friendly and not expose internal system details
- Format: Clear, concise message indicating what went wrong and how to correct
- Examples: "Invalid menu selection. Please enter a number between 1 and 5."
- Examples: "Todo with ID 5 does not exist. Please enter a valid ID."