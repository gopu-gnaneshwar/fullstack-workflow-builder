"""
Module: llm_handler.py
Purpose: Handles LLM node execution and attaches model metadata to response.
Author: Gnaneshwar Gopu
Date: 2026-01-10
"""

from app.schemas.node import Node
from app.schemas.execution import ExecutionContext
from app.llm.prompt_builder import build_prompt
from app.llm.openai_client import OpenAIClient
from app.utils.sanitization import sanitize_text


def llm_node_handler(node: Node, context: ExecutionContext) -> ExecutionContext:
    """
    Handles an LLM node. Builds prompt, queries OpenAI, logs usage,
    and attaches metadata (model, provider, tokens).
    """

    params = node.config.params or {}
    raw_query = params.get("query") or params.get("prompt")

    if not raw_query:
        raise ValueError(
            f"LLM node {node.id} requires 'query' or 'prompt' field in config.params"
        )

    query = sanitize_text(raw_query)

    # Include any context from previous nodes
    context_chunks = []
    for value in context.data.values():
        if isinstance(value, list):
            context_chunks.extend(value)

    prompt = build_prompt(query, context_chunks or None)

    client = OpenAIClient(model="gpt-3.5-turbo")
    response = client.generate(prompt)

    # Attach both result and model metadata
    context.data[node.id] = {
        "response": response,
        "metadata": {
            "model": client.model,
            "provider": "OpenAI",
            "source_node": node.id,
            "tokens_estimate": len(prompt.split()) + len(response.split())
        }
    }

    return context
