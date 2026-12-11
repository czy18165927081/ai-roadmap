import json
from datetime import datetime
from pathlib import Path
from typing import List

from .models import Task

# 基于当前文件位置定位：week2-todo/data/tasks.json
# 这样无论你在哪个目录执行 python，都能找到同一个文件
DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "tasks.json"


def load_tasks() -> List[Task]:
    try:
        with DATA_FILE.open("r", encoding="utf-8") as f:
            raw_tasks = json.load(f)
    except FileNotFoundError:
        # 文件不存在：不是错误，返回空列表
        return []
    except json.JSONDecodeError:
        # 文件内容不是合法 JSON（损坏）：也返回空列表，避免崩溃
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
