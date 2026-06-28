"""Node registry for inference backends."""

from __future__ import annotations

from collections.abc import Iterable

from gateway.app.backends.base import LLMBackend
from gateway.app.observability.metrics import set_backend_health
from gateway.app.routing.models import BackendSnapshot


class NodeRegistry:
    """In-memory registry of inference backends."""

    def __init__(self, backends: Iterable[LLMBackend]) -> None:
        self._backends = {backend.id: backend for backend in backends}

    def list_backends(self) -> list[LLMBackend]:
        """Return all registered backends."""

        return list(self._backends.values())

    def snapshots(self) -> list[BackendSnapshot]:
        """Return observable snapshots for all backends and update health metrics."""

        snapshots = [backend.snapshot() for backend in self.list_backends()]
        for snapshot in snapshots:
            set_backend_health(snapshot.id, snapshot.healthy)
        return snapshots

    def healthy_backends(self, model: str) -> list[LLMBackend]:
        """Return healthy backends that can serve the requested model."""

        healthy: list[LLMBackend] = []
        for backend in self.list_backends():
            snapshot = backend.snapshot()
            set_backend_health(snapshot.id, snapshot.healthy)
            if snapshot.healthy and backend.supports_model(model):
                healthy.append(backend)
        return healthy