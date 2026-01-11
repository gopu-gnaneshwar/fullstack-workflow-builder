from abc import ABC, abstractmethod
from typing import List


class LLMClient(ABC):
    @abstractmethod
    def generate(self, prompt: str) -> str:
        pass
