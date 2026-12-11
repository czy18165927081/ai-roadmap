import json
from datetime import datetime
from pathlib import Path
from typing import List

from .logger import logger
from .models import Task


def load_tasks() -> List[Task]:
    path = Path("data/tasks.json")
    try:
        with open(path, "r", encoding="utf-8") as f:
            raw_tasks = json.load(f)
    except FileNotFoundError:
        logger.debug("tasks.json 不存在，返回空列表")
        return []
    except json.JSONDecodeError:
        logger.debug("tasks.json 解析失败，返回空列表")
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

    logger.debug(f"load_tasks 读取到 {len(tasks)} 条任务")
    return tasks


def save_tasks(tasks: List[Task]) -> None:
    Path("data").mkdir(exist_ok=True)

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

    logger.debug(f"save_tasks 写入了 {len(tasks)} 条任务")
