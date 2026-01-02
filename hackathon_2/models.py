# hackathon_2/models.py

from dataclasses import dataclass

@dataclass
class Task:
    """Represents a single task in the todo list."""
    id: int
    title: str
    description: str
    completed: bool = False
