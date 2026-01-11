"""
Exception Definitions
Handles custom exceptions for clean user feedback.
Author: Gnaneshwar Gopu
"""

class WorkflowExecutionError(Exception):
    pass

class LLMServiceError(Exception):
    pass

class VectorStoreError(Exception):
    pass

class UploadValidationError(Exception):
    pass
