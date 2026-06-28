"""Simple routing policy for the MVP gateway."""

from __future__ import annotations

from typing import Any

from gateway.app.backends.base import BackendError, LLMBackend
from gateway.app.routing.models import RoutingAttempt, RoutingOutcome
from gateway.app.routing.registry import NodeRegistry


class NoBackendAvailableError(RuntimeError):
    """Raised when no backend can satisfy a request."""


class SimpleRouter:
    """Route requests to the lowest-latency healthy backend, with fallback."""

    def __init__(self, registry: NodeRegistry, *, policy: str = "least_latency") -> None:
        self._registry = registry
        self.policy = policy

    def select_backend(self, model: str) -> LLMBackend:
        """Select the preferred backend for a model."""

        candidates = self._ordered_candidates(model)
        if not candidates:
            raise NoBackendAvailableError(f"no healthy backend supports model {model}")
        return candidates[0]

    async def complete(self, request: Any) -> RoutingOutcome:
        """Route a completion request and fallback on backend errors."""

        candidates = self._ordered_candidates(request.model)
        if not candidates:
            raise NoBackendAvailableError(f"no healthy backend supports model {request.model}")

        attempts: list[RoutingAttempt] = []
        last_error: BackendError | None = None

        for backend in candidates:
            try:
                completion = await backend.complete(request)
            except BackendError as exc:
                last_error = exc
                attempts.append(RoutingAttempt(backend_id=backend.id, ok=False, reason=str(exc)))
                continue

            attempts.append(RoutingAttempt(backend_id=backend.id, ok=True, reason="ok"))
            return RoutingOutcome(
                backend_id=backend.id,
                model=completion.model,
                content=completion.content,
                policy=self.policy,
                attempts=attempts,
                prompt_tokens=completion.prompt_tokens,
                completion_tokens=completion.completion_tokens,
            )

        detail = f": {last_error}" if last_error else ""
        raise NoBackendAvailableError(f"all candidate backends failed for {request.model}{detail}")

    def _ordered_candidates(self, model: str) -> list[LLMBackend]:
        candidates = self._registry.healthy_backends(model)
        return sorted(
            candidates,
            key=lambda backend: (
                backend.snapshot().latency_ms,
                backend.snapshot().queue_depth,
                backend.id,
            ),
        )