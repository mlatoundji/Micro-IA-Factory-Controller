"""Routing domain models."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class BackendProfile:
    """Static backend profile used by mock and configured backends."""

    id: str
    kind: str
    models: tuple[str, ...]
    latency_ms: float
    queue_depth: int
    healthy: bool = True


@dataclass(frozen=True)
class BackendSnapshot:
    """Observable backend state used by the router."""

    id: str
    kind: str
    models: tuple[str, ...]
    healthy: bool
    latency_ms: float
    queue_depth: int


@dataclass(frozen=True)
class BackendCompletion:
    """Backend completion result before API serialization."""

    model: str
    content: str
    prompt_tokens: int
    completion_tokens: int


@dataclass(frozen=True)
class RoutingAttempt:
    """One backend attempt during routing."""

    backend_id: str
    ok: bool
    reason: str


@dataclass(frozen=True)
class RoutingOutcome:
    """Final routing result returned to the API layer."""

    backend_id: str
    model: str
    content: str
    policy: str
    attempts: list[RoutingAttempt]
    prompt_tokens: int
    completion_tokens: int

    @property
    def failed_attempts(self) -> list[RoutingAttempt]:
        """Return attempts that failed before the successful backend."""

        return [attempt for attempt in self.attempts if not attempt.ok]