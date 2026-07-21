"""API client for Local AI Bridge."""

from __future__ import annotations

import aiohttp


class LocalAIBridgeClient:
    """Client for communicating with the Ultron backend."""

    def __init__(self, backend_url: str) -> None:
        self._backend_url = backend_url.rstrip("/")

    async def chat(self, message: str) -> str:
        """Send a message to the backend."""

        async with aiohttp.ClientSession() as session:
            async with session.post(
                f"{self._backend_url}/chat",
                json={"message": message},
            ) as response:
                response.raise_for_status()

                data = await response.json()

        return data["response"]