# Data Model: Console Todo Application

## Entities

### TodoItem
**Description**: Represents a single todo item with all required attributes.

**Fields**:
- `id` (integer): Unique sequential identifier assigned when the item is created
- `title` (string): Required title of the todo item (non-empty validation required)
- `description` (string): Optional description of the todo item (can be empty/null)
- `completed` (boolean): Status indicator showing if the item is completed (default: false)

**Validation Rules**:
- `id` must be unique within the current session
- `title` must not be empty or null
- `completed` must be a boolean value

**State Transitions**:
- Initial state: `completed = false`
- Transition to complete: `completed = true` (via complete operation)
- No transition back to incomplete in current spec (though implementation could allow this)

### TodoList
**Description**: Collection container for TodoItem objects stored in memory during application runtime.

**Fields**:
- `items` (list/dict): Collection of TodoItem objects
- `next_id` (integer): Counter for assigning the next available ID to new items

**Operations**:
- Add: Insert a new TodoItem to the collection
- Get All: Retrieve all TodoItems in the collection
- Get by ID: Retrieve a specific TodoItem by its ID
- Update by ID: Modify a specific TodoItem by its ID (e.g., mark as complete)
- Delete by ID: Remove a specific TodoItem from the collection by its ID

**Validation Rules**:
- IDs must be unique within the collection
- Operations with invalid IDs must return appropriate error states
- Items with empty titles cannot be added to the collection

## Relationships
- TodoList contains zero or more TodoItem objects
- Each TodoItem belongs to exactly one TodoList (the in-memory collection)