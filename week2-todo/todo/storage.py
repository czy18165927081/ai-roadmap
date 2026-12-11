import json
from datetime import datetime
from pathlib import Path
from typing import List

from .models import Task

DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "tasks.json"


def load_tasks() -> List[Task]:
    path = DATA_FILE
    try:
        with open(path, "r", encoding="utf-8") as f:
            raw_tasks = json.load(f)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        return []

    tasks = []
    for item in raw_tasks:
        tasks.append(
            Task(
                id=item["id"],
                title=item["title"],
                done=item.get("done", False),
                created_at=datetime.fromisoformat(item["created_at"]),
            )
        )
    return tasks


def save_tasks(tasks: List[Task]) -> None:
    pass
