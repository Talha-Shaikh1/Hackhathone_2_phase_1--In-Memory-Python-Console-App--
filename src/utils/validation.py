"""
Validation utilities for the Todo Console Application.
"""


def validate_task_title(title: str) -> tuple[bool, str]:
    """
    Validate a task title.

    Args:
        title: The title to validate

    Returns:
        Tuple of (is_valid, error_message)
    """
    if not title or not title.strip():
        return False, "Title must not be empty or contain only whitespace"

    if len(title) > 200:
        return False, "Title must not exceed 200 characters"

    return True, ""


def validate_task_description(description: str) -> tuple[bool, str]:
    """
    Validate a task description.

    Args:
        description: The description to validate

    Returns:
        Tuple of (is_valid, error_message)
    """
    if description and len(description) > 1000:
        return False, "Description must not exceed 1000 characters"

    return True, ""


def validate_task_id(task_id: int) -> tuple[bool, str]:
    """
    Validate a task ID.

    Args:
        task_id: The ID to validate

    Returns:
        Tuple of (is_valid, error_message)
    """
    if not isinstance(task_id, int) or task_id <= 0:
        return False, "Task ID must be a positive integer"

    return True, ""


def is_valid_integer(input_str: str) -> bool:
    """
    Check if a string represents a valid integer.

    Args:
        input_str: The string to check

    Returns:
        True if the string is a valid integer, False otherwise
    """
    try:
        int(input_str)
        return True
    except ValueError:
        return False