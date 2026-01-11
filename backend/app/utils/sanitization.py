"""
Module: sanitization.py
Purpose: Utility functions to sanitize user inputs and prevent injection risks.
Author: Gnaneshwar Gopu
Date: 2026-01-10
"""

import re
import os

# Regex patterns to remove suspicious prompt-injection tokens
DANGEROUS_TOKENS = [r"<<.*?>>", r'""".*?"""', r"{.*?}"]


def sanitize_text(text: str) -> str:
    """
    Removes potentially dangerous prompt-injection tokens from input.
    """
    for pattern in DANGEROUS_TOKENS:
        text = re.sub(pattern, "", text, flags=re.DOTALL)
    return text.strip()


def sanitize_filename(filename: str) -> str:
    """
    Normalize filename to prevent path traversal or invalid characters.
    Keeps only alphanumerics, dashes, underscores, dots.
    Verifies it ends with .pdf
    """
    base = os.path.basename(filename)
    base = re.sub(r"[^a-zA-Z0-9_.-]", "_", base)
    if not base.lower().endswith(".pdf"):
        raise ValueError("Only .pdf files are allowed.")
    return base[:100]  # Limit to 100 chars max
