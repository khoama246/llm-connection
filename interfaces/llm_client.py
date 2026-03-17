from abc import ABC, abstractmethod


class LLMClient(ABC):
    """An interface for all LLM client"""

    @abstractmethod
    def generate(self, prompt: str) -> None:
        pass
