from dataclasses import dataclass
from datetime import datetime, timezone


@dataclass
class Task:
    title: str
    description: str = ""
    priority: str = "medium"
    completed: bool = False
    created_at: str = ""
    id: int | None = None

    @classmethod
    def new(cls, title, description="", priority="medium"):
        return cls(title=title, description=description, priority=priority,
                   created_at=datetime.now(timezone.utc).isoformat())
