import json
from datetime import datetime
from pathlib import Path
from typing import List

from .models import Task


def load_tasks() -> List[Task]:
    path = Path("data/tasks.json")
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
    # 确保 data 目录存在；exist_ok=True 表示已存在时不报错
    Path("data").mkdir(exist_ok=True)

    # Task 是 dataclass，json 不能直接序列化 datetime
    # 所以手动转成 dict，并把 created_at 转成 ISO 字符串
    data = [
        {
            "id": task.id,
            "title": task.title,
            "done": task.done,
            "created_at": task.created_at.isoformat(),
        }
        for task in tasks
    ]

    with open("data/tasks.json", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
