"""Backend adapter interfaces."""

from __future__ import annotations

from typing import Any, Protocol

from gateway.app.routing.models import BackendCompletion, BackendSnapshot


class BackendError(RuntimeError):
    """Raised when an inference backend cannot complete a request."""


class LLMBackend(Protocol):
    """Protocol implemented by all LLM backend adapters."""

    @property
    def id(self) -> str:
        """Return the stable backend identifier."""

    def snapshot(self) -> BackendSnapshot:
        """Return the latest observable backend state."""

    def supports_model(self, model: str) -> bool:
        """Return whether this backend can serve the requested model."""

    async def complete(self, request: Any) -> BackendCompletion:
        """Complete a chat request."""