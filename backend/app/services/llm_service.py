"""
LLM Service
Handles prompt building and OpenAI integration with error resilience.
Author: Gnaneshwar Gopu
"""

from app.schemas.node import Node
from app.schemas.execution import ExecutionContext
from app.llm.prompt_builder import build_prompt
from app.llm.openai_client import OpenAIClient
from app.utils.sanitization import sanitize_text
from app.core.exception import LLMServiceError


def run_llm_node(node: Node, context: ExecutionContext) -> ExecutionContext:
    params = node.config.params or {}
    raw_query = params.get("query") or params.get("prompt")

    if not raw_query:
        raise ValueError(f"LLM node {node.id} missing query/prompt")

    query = sanitize_text(raw_query)

    context_chunks = []
    for value in context.data.values():
        if isinstance(value, list):
            context_chunks.extend(value)

    prompt = build_prompt(query, context_chunks or None)
    client = OpenAIClient()

    try:
        result = client.generate(prompt)
    except LLMServiceError as e:
        context.errors.append(str(e))
        result = "LLM unavailable. Using fallback output."

    context.data[node.id] = {
        "response": result,
        "metadata": {
            "model": client.model,
            "provider": "OpenAI",
            "tokens_estimate": len(prompt.split()) + len(result.split())
        }
    }

    return context
