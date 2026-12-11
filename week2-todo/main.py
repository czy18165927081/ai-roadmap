from typing import List

from todo.errors import TaskNotFoundError, TodoError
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


def list_tasks() -> List[Task]:
    tasks = load_tasks()

    if not tasks:
        print("当前没有任务")
    else:
        for task in tasks:
            mark = "x" if task.done else " "
            print(f"[{task.id}] [{mark}] {task.title}")

    # 列出任务本身不改数据，但按任务要求统一调用 save_tasks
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


def main() -> None:
    while True:
        print("\n===== todo =====")
        print("1. 添加任务")
        print("2. 完成任务")
        print("3. 列出任务")
        print("4. 删除任务")
        print("0. 退出")

        choice = input("请选择：").strip()

        try:
            if choice == "1":
                title = input("请输入标题：")
                task = add_task(title)
                print(f"添加成功：{task.title}")

            elif choice == "2":
                task_id = int(input("请输入任务 id："))
                task = complete_task(task_id)
                print(f"已完成：{task.title}")

            elif choice == "3":
                list_tasks()

            elif choice == "4":
                task_id = int(input("请输入任务 id："))
                delete_task(task_id)
                print("删除成功")

            elif choice == "0":
                print("已退出")
                break

            else:
                print("无效选择")

        except TodoError as e:
            # 自定义异常：任务不存在等
            print(f"操作失败：{e}")
        except ValueError as e:
            # 空标题、int() 转换失败等
            print(f"输入错误：{e}")


if __name__ == "__main__":
    main()
