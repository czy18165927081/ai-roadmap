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
            save_tasks(tasks)  # save_tasks 目前仍是 pass，持久化以后再补
            return task

    # 遍历完都没找到，主动抛自定义异常
    raise TaskNotFoundError(f"任务 {task_id} 不存在")


if __name__ == "__main__":
    try:
        # 这里故意用不存在的 id 来测试异常捕获
        task = complete_task(1)
        print(f"任务已完成：{task.title}")
    except TodoError as e:
        # TaskNotFoundError 是 TodoError 的子类，会被这里统一接住
        print(f"操作失败：{e}")
