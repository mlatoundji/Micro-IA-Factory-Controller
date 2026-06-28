"""Prometheus metrics for the gateway."""

from __future__ import annotations

from prometheus_client import CollectorRegistry, Counter, Gauge, Histogram

METRICS_REGISTRY = CollectorRegistry()

LLM_REQUEST_TOTAL = Counter(
    "llm_request_total",
    "Total number of LLM gateway requests.",
    ["backend_id", "status"],
    registry=METRICS_REGISTRY,
)

LLM_REQUEST_DURATION_SECONDS = Histogram(
    "llm_request_duration_seconds",
    "End-to-end LLM gateway request duration in seconds.",
    ["backend_id"],
    buckets=(0.005, 0.01, 0.025, 0.05, 0.1, 0.25, 0.5, 1.0, 2.5, 5.0),
    registry=METRICS_REGISTRY,
)

LLM_BACKEND_SELECTED_TOTAL = Counter(
    "llm_backend_selected_total",
    "Number of times a backend was selected by the router.",
    ["backend_id", "policy"],
    registry=METRICS_REGISTRY,
)

LLM_BACKEND_FAILOVER_TOTAL = Counter(
    "llm_backend_failover_total",
    "Number of backend failovers.",
    ["from_backend", "to_backend", "reason"],
    registry=METRICS_REGISTRY,
)

LLM_BACKEND_HEALTH = Gauge(
    "llm_backend_health",
    "Backend health state: 1 for healthy, 0 for unhealthy.",
    ["backend_id"],
    registry=METRICS_REGISTRY,
)


def record_gateway_request(backend_id: str, status: str, duration_seconds: float) -> None:
    """Record a completed gateway request."""

    LLM_REQUEST_TOTAL.labels(backend_id=backend_id, status=status).inc()
    LLM_REQUEST_DURATION_SECONDS.labels(backend_id=backend_id).observe(duration_seconds)


def record_backend_selected(backend_id: str, policy: str) -> None:
    """Record the backend selected by the router."""

    LLM_BACKEND_SELECTED_TOTAL.labels(backend_id=backend_id, policy=policy).inc()


def record_backend_failover(from_backend: str, to_backend: str, reason: str) -> None:
    """Record a failover between two backends."""

    LLM_BACKEND_FAILOVER_TOTAL.labels(
        from_backend=from_backend,
        to_backend=to_backend,
        reason=reason[:80],
    ).inc()


def set_backend_health(backend_id: str, healthy: bool) -> None:
    """Set the latest backend health gauge value."""

    LLM_BACKEND_HEALTH.labels(backend_id=backend_id).set(1 if healthy else 0)