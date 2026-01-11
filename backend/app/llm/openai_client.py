"""
OpenAI Client Wrapper
Handles prompt completion and fallback on API failure.
Author: Gnaneshwar Gopu
"""

import os
import openai
from openai import OpenAIError, RateLimitError, APIConnectionError
from app.core.logging import log_ai_usage
from app.core.exception import LLMServiceError

openai.api_key = os.getenv("OPENAI_API_KEY")


class OpenAIClient:
    def __init__(self, model: str = "gpt-3.5-turbo"):
        self.model = model

    def generate(self, prompt: str) -> str:
        try:
            response = openai.ChatCompletion.create(
                model=self.model,
                messages=[{"role": "user", "content": prompt}],
                temperature=0.7,
                max_tokens=500,
            )
            result = response.choices[0].message.content.strip()
            tokens = len(prompt.split()) + len(result.split())

            log_ai_usage(model=self.model, prompt=prompt, estimated_tokens=tokens)
            return result

        except (RateLimitError, APIConnectionError) as e:
            raise LLMServiceError(f"LLM unavailable or quota exceeded: {str(e)}")
        except Exception as e:
            raise LLMServiceError(f"Unexpected LLM failure: {str(e)}")
