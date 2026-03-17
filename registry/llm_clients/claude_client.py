import os

import anthropic

from config.llm_client_config import LLMConfig
from interfaces.llm_client import LLMClient


class ClaudeClient(LLMClient):
    """Client for Claude"""

    def __init__(self):
        api_key = LLMConfig().get_claude_api_key()
        self._client = anthropic.Anthropic(api_key=api_key)

    def generate(self, prompt: str) -> None:
        """Excute call claudeAI external API

        Args:
            prompt (str): prompt want to send to LLM
        """
        response = self._client.messages.create(
            model="claude-3-5-sonnet",
            max_tokens=1000,
            messages=[{"role": "user", "content": prompt}],
        )

        print(f"[Claude]: {response.content} ")
