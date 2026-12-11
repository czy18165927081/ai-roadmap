from todo.models import Task
from todo.storage import load_tasks, save_tasks


def add_task(title: str) -> Task:
    # 主动抛异常：标题为空（包括纯空格）时不允许添加
    if not title or not title.strip():
        raise ValueError("标题不能为空")

    tasks = load_tasks()

    # 生成一个新 id：取现有最大 id + 1
    next_id = max((task.id for task in tasks), default=0) + 1
    task = Task(id=next_id, title=title)

    tasks.append(task)
    save_tasks(tasks)  # 今天 save_tasks 仍是 pass，持久化以后再补
    return task


if __name__ == "__main__":
    for title in ["", "   ", "学习异常处理"]:
        try:
            task = add_task(title)
        except ValueError as e:
            print(f"添加失败：{e}")
        else:
            print(f"添加成功：{task.title}")
