# Data Model: Todo Console App Basic Task CRUD

## Task Entity

### Fields
- **id**: Integer (auto-incremented, required)
  - Unique identifier for each task
  - Auto-generated when a new task is created
  - Used for referencing tasks in operations

- **title**: String (required)
  - The main title/description of the task
  - Cannot be empty (validation required)
  - Maximum length: 200 characters (practical limit)

- **description**: String (optional)
  - Additional details about the task
  - Can be empty or null
  - Maximum length: 1000 characters (practical limit)

- **completed**: Boolean (default: False)
  - Indicates whether the task is completed
  - Can be toggled between True/False
  - Default value is False when creating new tasks

### Relationships
- No relationships with other entities (standalone entity)

### Validation Rules
- Title must not be empty or contain only whitespace
- ID must be unique within the task collection
- ID must be a positive integer
- Title and description must not exceed maximum lengths

### State Transitions
- `pending` (completed=False) → `completed` (completed=True): When user marks task as complete
- `completed` (completed=True) → `pending` (completed=False): When user marks task as incomplete

## Task Collection

### Structure
- Stored as a Python list of Task dictionaries
- Access via integer index corresponding to task ID
- Maintains insertion order (tasks appear in order created)

### Operations
- Add: Append new task to the list
- Read: Retrieve task by ID
- Update: Modify task fields by ID
- Delete: Remove task by ID
- List: Retrieve all tasks
- Find: Search tasks by completion status