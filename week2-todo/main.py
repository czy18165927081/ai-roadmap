import argparse
from typing import List, Optional

from todo.errors import TaskNotFoundError, TodoError
from todo.logger import logger
from todo.models import Task
from todo.storage import load_tasks, save_tasks


def add_task(title: str) -> Task:
    if not title or not title.strip():
        raise ValueError("标题不能为空")

    tasks = load_tasks()
    next_id = max((task.id for task in tasks), default=0) + 1
    task = Task(id=next_id, title=title)

    tasks.append(task)
    save_tasks(tasks)
    return task


def complete_task(task_id: int) -> Task:
    tasks = load_tasks()

    for task in tasks:
        if task.id == task_id:
            task.done = True
            save_tasks(tasks)
            return task

    raise TaskNotFoundError(f"任务 {task_id} 不存在")


def filter_undone_tasks(tasks: List[Task]) -> List[Task]:
    # 列表推导式：只保留未完成的任务
    return [task for task in tasks if not task.done]


def list_tasks() -> List[Task]:
    tasks = load_tasks()
    undone_tasks = filter_undone_tasks(tasks)

    if not undone_tasks:
        logger.info("当前没有未完成任务")
    else:
        for task in undone_tasks:
            logger.info(f"[{task.id}] [ ] {task.title}")

    logger.debug(f"列出未完成任务：{len(undone_tasks)}/{len(tasks)}")
    save_tasks(tasks)
    return tasks


def delete_task(task_id: int) -> None:
    tasks = load_tasks()

    for index, task in enumerate(tasks):
        if task.id == task_id:
            del tasks[index]
            save_tasks(tasks)
            return

    raise TaskNotFoundError(f"任务 {task_id} 不存在")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="简单的 todo 命令行工具")
    subparsers = parser.add_subparsers(dest="command", required=True)

    add_parser = subparsers.add_parser("add", help="添加任务")
    add_parser.add_argument("title", help="任务标题")

    subparsers.add_parser("list", help="列出未完成任务")

    done_parser = subparsers.add_parser("done", help="完成任务")
    done_parser.add_argument("task_id", type=int, help="任务 id")

    delete_parser = subparsers.add_parser("delete", help="删除任务")
    delete_parser.add_argument("task_id", type=int, help="任务 id")

    return parser


def main(argv: Optional[List[str]] = None) -> None:
    parser = build_parser()
    args = parser.parse_args(argv)

    logger.debug(f"收到命令：{args}")

    try:
        if args.command == "add":
            task = add_task(args.title)
            logger.info(f"添加成功：[{task.id}] {task.title}")

        elif args.command == "list":
            list_tasks()

        elif args.command == "done":
            task = complete_task(args.task_id)
            logger.info(f"已完成：[{task.id}] {task.title}")

        elif args.command == "delete":
            delete_task(args.task_id)
            logger.info(f"删除成功：id={args.task_id}")

    except TodoError as e:
        logger.error(f"操作失败：{e}")
    except ValueError as e:
        logger.error(f"输入错误：{e}")


if __name__ == "__main__":
    main()
