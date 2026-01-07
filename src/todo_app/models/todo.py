"""
Todo model representing a single todo item with an ID, description, and completion status.
"""

from dataclasses import dataclass
from typing import Optional


@dataclass
class Todo:
    """
    Represents a single todo item with an ID, description, and completion status.
    """
    id: int
    description: str
    completed: bool = False
    _skip_validation: bool = False  # Flag to skip validation during internal operations

    def __post_init__(self):
        """Validate the Todo instance after initialization."""
        if not self._skip_validation:
            if not isinstance(self.id, int) or self.id <= 0:
                raise ValueError("ID must be a positive integer")

            if not self.description or not isinstance(self.description, str):
                raise ValueError("Description must be a non-empty string")

            if len(self.description) > 1000:
                raise ValueError("Description must be 1000 characters or less")

            if not isinstance(self.completed, bool):
                raise ValueError("Completed status must be a boolean")

    @staticmethod
    def create_without_validation(id: int, description: str, completed: bool = False):
        """
        Create a Todo instance without validation (for internal use).

        Args:
            id: The ID for the todo
            description: The description for the todo
            completed: The completion status for the todo

        Returns:
            A new Todo instance with validation skipped
        """
        return Todo(id=id, description=description, completed=completed, _skip_validation=True)

    @staticmethod
    def validate_description(description: str) -> None:
        """
        Validate a todo description.

        Args:
            description: The description to validate

        Raises:
            ValueError: If the description is invalid
        """
        if not description or not isinstance(description, str):
            raise ValueError("Description must be a non-empty string")

        if len(description) > 1000:
            raise ValueError("Description must be 1000 characters or less")