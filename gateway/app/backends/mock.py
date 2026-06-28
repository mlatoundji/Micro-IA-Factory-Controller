"""Mock inference backends for local routing demonstrations."""

from __future__ import annotations

import asyncio
from typing import Any

from gateway.app.backends.base import BackendError
from gateway.app.routing.models import BackendCompletion, BackendProfile, BackendSnapshot


class MockBackend:
    """Deterministic mock backend used before real Jetson integration."""

    def __init__(self, profile: BackendProfile, *, should_fail: bool = False) -> None:
        self._profile = profile
        self._should_fail = should_fail

    @property
    def id(self) -> str:
        return self._profile.id

    def snapshot(self) -> BackendSnapshot:
        return BackendSnapshot(
            id=self._profile.id,
            kind=self._profile.kind,
            models=self._profile.models,
            healthy=self._profile.healthy,
            latency_ms=self._profile.latency_ms,
            queue_depth=self._profile.queue_depth,
        )

    def supports_model(self, model: str) -> bool:
        return model in self._profile.models

    async def complete(self, request: Any) -> BackendCompletion:
        if self._should_fail or not self._profile.healthy:
            raise BackendError(f"backend {self.id} is unavailable")

        if not self.supports_model(request.model):
            raise BackendError(f"backend {self.id} does not support model {request.model}")

        await asyncio.sleep(self._profile.latency_ms / 1000)

        prompt = _last_user_message(request.messages)
        content = f"[{self.id}] mock response for '{prompt}'"
        prompt_tokens = _count_tokens(" ".join(message.content for message in request.messages))
        completion_tokens = _count_tokens(content)

        return BackendCompletion(
            model=request.model,
            content=content,
            prompt_tokens=prompt_tokens,
            completion_tokens=completion_tokens,
        )


def build_default_mock_backends() -> list[MockBackend]:
    """Build the default backend pool for the MVP gateway."""

    supported_models = ("mock-llm", "qwen2.5-0.5b-instruct")
    return [
        MockBackend(
            BackendProfile(
                id="mock-fast",
                kind="mock",
                models=supported_models,
                latency_ms=5.0,
                queue_depth=0,
            )
        ),
        MockBackend(
            BackendProfile(
                id="mock-safe-fallback",
                kind="mock",
                models=supported_models,
                latency_ms=25.0,
                queue_depth=0,
            )
        ),
    ]


def _last_user_message(messages: list[Any]) -> str:
    for message in reversed(messages):
        if message.role == "user":
            return message.content
    return messages[-1].content if messages else "empty prompt"


def _count_tokens(text: str) -> int:
    return len(text.split()) if text.strip() else 0