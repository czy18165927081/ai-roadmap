class TodoError(Exception):
    """todo 应用的自定义异常基类。"""


class TaskNotFoundError(TodoError):
    """按 id 查找任务但找不到时抛出。"""
