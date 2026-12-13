import re
import time
from datetime import datetime
from functools import wraps
from pathlib import Path
from types import TracebackType
from typing import Any, Callable, Iterable, Iterator, Optional, Type

from .logger import logger
from .models import Task


def timer(func: Callable[..., Any]) -> Callable[..., Any]:
    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        start = time.perf_counter()
        try:
            return func(*args, **kwargs)
        finally:
            elapsed_ms = (time.perf_counter() - start) * 1000
            logger.debug("%s 耗时 %.2f ms", func.__name__, elapsed_ms)

    return wrapper


class FileLogContext:
    def __init__(self, action: str, path: Path = Path("logs/operations.log")) -> None:
        self.action = action
        self.path = path

    def __enter__(self) -> "FileLogContext":
        return self

    def __exit__(
        self,
        exc_type: Optional[Type[BaseException]],
        exc: Optional[BaseException],
        tb: Optional[TracebackType],
    ) -> bool:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        timestamp = datetime.now().isoformat(timespec="seconds")

        if exc_type is None:
            message = f"{timestamp} | {self.action} | SUCCESS\n"
        else:
            message = (
                f"{timestamp} | {self.action} | FAILED | "
                f"{exc_type.__name__}: {exc}\n"
            )

        with self.path.open("a", encoding="utf-8") as f:
            f.write(message)

        return False


def iter_tasks(tasks: Iterable[Task]) -> Iterator[Task]:
    for task in tasks:
        yield task


def normalize_title(title: str) -> str:
    return re.sub(r"\s+", " ", title).strip()
