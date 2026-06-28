"""FastAPI entrypoint for the Micro-IA Factory Controller gateway."""

from __future__ import annotations

from fastapi import FastAPI

from gateway.app.api.chat import router as chat_router
from gateway.app.api.metrics import router as metrics_router
from gateway.app.backends.mock import build_default_mock_backends
from gateway.app.routing.registry import NodeRegistry
from gateway.app.routing.router import SimpleRouter


def create_app() -> FastAPI:
    """Create and configure the FastAPI application."""

    app = FastAPI(
        title="Micro-IA Factory Controller",
        description="Observable LLM gateway with simple routing.",
        version="0.1.0",
    )

    registry = NodeRegistry(build_default_mock_backends())
    app.state.node_registry = registry
    app.state.llm_router = SimpleRouter(registry=registry, policy="least_latency")

    @app.get("/health", tags=["system"])
    async def health() -> dict[str, str]:
        return {"status": "ok", "service": "micro-ia-factory-controller"}

    app.include_router(metrics_router)
    app.include_router(chat_router)

    return app


app = create_app()