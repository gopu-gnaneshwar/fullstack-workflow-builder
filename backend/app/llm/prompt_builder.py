from typing import List


def build_prompt(
    user_query: str,
    context_chunks: List[str] | None = None
) -> str:
    prompt = ""

    if context_chunks:
        prompt += "Context:\n"
        for chunk in context_chunks:
            prompt += f"- {chunk}\n"

    prompt += f"\nUser Query:\n{user_query}\n"
    return prompt
