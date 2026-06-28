"""Chat completions API."""

from __future__ import annotations

import time

from fastapi import APIRouter, HTTPException, Request, status

from gateway.app.api.schemas import ChatCompletionRequest, ChatCompletionResponse
from gateway.app.backends.base import BackendError
from gateway.app.observability.metrics import (
    record_backend_failover,
    record_backend_selected,
    record_gateway_request,
)
from gateway.app.routing.router import NoBackendAvailableError, SimpleRouter

router = APIRouter(tags=["chat"])


@router.post("/v1/chat/completions", response_model=ChatCompletionResponse)
async def chat_completions(
    payload: ChatCompletionRequest,
    request: Request,
) -> ChatCompletionResponse:
    """Handle a partial OpenAI-compatible chat completion request."""

    if payload.stream:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Streaming SSE is not implemented in the MVP gateway yet.",
        )

    started_at = time.perf_counter()
    router_engine: SimpleRouter = request.app.state.llm_router

    try:
        outcome = await router_engine.complete(payload)
    except NoBackendAvailableError as exc:
        record_gateway_request("none", "error", time.perf_counter() - started_at)
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=str(exc),
        ) from exc
    except BackendError as exc:
        record_gateway_request("none", "error", time.perf_counter() - started_at)
        raise HTTPException(status_code=status.HTTP_502_BAD_GATEWAY, detail=str(exc)) from exc

    duration_seconds = time.perf_counter() - started_at
    record_gateway_request(outcome.backend_id, "success", duration_seconds)
    record_backend_selected(outcome.backend_id, outcome.policy)

    for failed_attempt in outcome.failed_attempts:
        record_backend_failover(
            from_backend=failed_attempt.backend_id,
            to_backend=outcome.backend_id,
            reason=failed_attempt.reason,
        )

    return ChatCompletionResponse.from_routing_outcome(outcome)