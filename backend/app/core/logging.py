"""
Module: logging.py
Purpose: Central logging logic for AI usage and other backend events.
Author: Gnaneshwar Gopu
Date: 2026-01-10
"""

import datetime


def log_ai_usage(model: str, prompt: str, estimated_tokens: int):
    """
    Logs usage of an AI model including timestamp and token estimate.
    """
    timestamp = datetime.datetime.utcnow().isoformat()
    print(
        f"[AI USAGE] {timestamp} | Model: {model} | Tokens: ~{estimated_tokens} | Prompt Length: {len(prompt)} chars"
    )
