import os

from config.llm_client_config import LLMConfig
from interfaces.llm_client import LLMClient
from openai import OpenAI


class OpenClient(LLMClient):
    """Client for OpenAI"""

    _client = None

    def __init__(self):
        """OpenClient constructor"""

        api_key = LLMConfig().get_openai_api_key()
        self._client = OpenAI(api_key=api_key)

    def generate(self, prompt: str) -> None:
        """Excute call OpenAI external API

        Args:
            prompt (str): prompt want to send to LLM
        """

        response = self._client.responses.create(model="gpt-5.4", input=prompt)

        print(f"[OpenAI]: {response.output_text}")
