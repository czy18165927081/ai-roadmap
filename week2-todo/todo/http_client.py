from typing import Any, Dict, Optional

import httpx


def fetch_json_sync(
    url: str,
    transport: Optional[httpx.BaseTransport] = None,
) -> Dict[str, Any]:
    with httpx.Client(transport=transport, timeout=10.0) as client:
        response = client.get(url)
        response.raise_for_status()
        return response.json()


async def fetch_json_async(
    url: str,
    transport: Optional[httpx.AsyncBaseTransport] = None,
) -> Dict[str, Any]:
    async with httpx.AsyncClient(transport=transport, timeout=10.0) as client:
        response = await client.get(url)
        response.raise_for_status()
        return response.json()
