"""API schemas for the partial OpenAI-compatible gateway."""

from __future__ import annotations

import time
import uuid
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

from gateway.app.routing.models import RoutingOutcome


class ChatMessage(BaseModel):
    """A chat message compatible with the OpenAI message shape."""

    role: Literal["system", "user", "assistant", "tool"]
    content: str


class ChatCompletionRequest(BaseModel):
    """Partial OpenAI-compatible chat completion request."""

    model_config = ConfigDict(extra="allow")

    model: str = "mock-llm"
    messages: list[ChatMessage] = Field(default_factory=list)
    stream: bool = False
    temperature: float | None = None
    max_tokens: int | None = None
    priority: Literal["low", "normal", "high"] = "normal"


class ChatCompletionResponseMessage(BaseModel):
    """Assistant response message."""

    role: Literal["assistant"] = "assistant"
    content: str


class ChatCompletionChoice(BaseModel):
    """OpenAI-like response choice."""

    index: int = 0
    message: ChatCompletionResponseMessage
    finish_reason: str = "stop"


class ChatCompletionUsage(BaseModel):
    """Token usage approximation for the MVP mock backend."""

    prompt_tokens: int
    completion_tokens: int
    total_tokens: int


class ChatCompletionResponse(BaseModel):
    """Partial OpenAI-compatible chat completion response with routing metadata."""

    id: str
    object: Literal["chat.completion"] = "chat.completion"
    created: int
    model: str
    choices: list[ChatCompletionChoice]
    usage: ChatCompletionUsage
    backend_id: str
    routing_policy: str
    routing_attempts: list[str]

    @classmethod
    def from_routing_outcome(cls, outcome: RoutingOutcome) -> ChatCompletionResponse:
        """Build an API response from a routing outcome."""

        return cls(
            id=f"chatcmpl-{uuid.uuid4().hex}",
            created=int(time.time()),
            model=outcome.model,
            choices=[
                ChatCompletionChoice(
                    message=ChatCompletionResponseMessage(content=outcome.content),
                )
            ],
            usage=ChatCompletionUsage(
                prompt_tokens=outcome.prompt_tokens,
                completion_tokens=outcome.completion_tokens,
                total_tokens=outcome.prompt_tokens + outcome.completion_tokens,
            ),
            backend_id=outcome.backend_id,
            routing_policy=outcome.policy,
            routing_attempts=[attempt.backend_id for attempt in outcome.attempts],
        )