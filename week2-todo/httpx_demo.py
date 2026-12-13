import asyncio
from typing import Any, Dict

import httpx

from todo.http_client import fetch_json_async, fetch_json_sync

DEMO_URL = "https://example.com/api/todo"


def mock_handler(request: httpx.Request) -> httpx.Response:
    return httpx.Response(
        200,
        json={
            "method": request.method,
            "url": str(request.url),
            "source": "httpx-mock",
        },
    )


def main() -> None:
    sync_result: Dict[str, Any] = fetch_json_sync(
        DEMO_URL, transport=httpx.MockTransport(mock_handler)
    )
    async_result: Dict[str, Any] = asyncio.run(
        fetch_json_async(DEMO_URL, transport=httpx.MockTransport(mock_handler))
    )

    print("同步结果：", sync_result)
    print("异步结果：", async_result)


if __name__ == "__main__":
    main()
