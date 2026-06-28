import asyncio

from gateway.app.api.schemas import ChatCompletionRequest
from gateway.app.backends.mock import MockBackend
from gateway.app.routing.models import BackendProfile
from gateway.app.routing.registry import NodeRegistry
from gateway.app.routing.router import SimpleRouter


def test_least_latency_selects_fastest_healthy_backend() -> None:
    slow = MockBackend(
        BackendProfile(
            id="slow",
            kind="mock",
            models=("mock-llm",),
            latency_ms=50.0,
            queue_depth=0,
        )
    )
    fast = MockBackend(
        BackendProfile(
            id="fast",
            kind="mock",
            models=("mock-llm",),
            latency_ms=5.0,
            queue_depth=0,
        )
    )
    router = SimpleRouter(NodeRegistry([slow, fast]))

    selected = router.select_backend("mock-llm")

    assert selected.id == "fast"


def test_router_ignores_unhealthy_backends() -> None:
    unhealthy_fast = MockBackend(
        BackendProfile(
            id="unhealthy-fast",
            kind="mock",
            models=("mock-llm",),
            latency_ms=1.0,
            queue_depth=0,
            healthy=False,
        )
    )
    healthy_slow = MockBackend(
        BackendProfile(
            id="healthy-slow",
            kind="mock",
            models=("mock-llm",),
            latency_ms=20.0,
            queue_depth=0,
        )
    )
    router = SimpleRouter(NodeRegistry([unhealthy_fast, healthy_slow]))

    selected = router.select_backend("mock-llm")

    assert selected.id == "healthy-slow"


def test_router_fallbacks_when_preferred_backend_fails() -> None:
    failing_fast = MockBackend(
        BackendProfile(
            id="failing-fast",
            kind="mock",
            models=("mock-llm",),
            latency_ms=1.0,
            queue_depth=0,
        ),
        should_fail=True,
    )
    fallback = MockBackend(
        BackendProfile(
            id="fallback",
            kind="mock",
            models=("mock-llm",),
            latency_ms=10.0,
            queue_depth=0,
        )
    )
    router = SimpleRouter(NodeRegistry([failing_fast, fallback]))
    request = ChatCompletionRequest(
        model="mock-llm",
        messages=[{"role": "user", "content": "ping"}],
    )

    outcome = asyncio.run(router.complete(request))

    assert outcome.backend_id == "fallback"
    assert [attempt.backend_id for attempt in outcome.attempts] == ["failing-fast", "fallback"]
    assert outcome.failed_attempts[0].backend_id == "failing-fast"