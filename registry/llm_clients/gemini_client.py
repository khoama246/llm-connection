import os

from google import genai

from config.llm_client_config import LLMConfig
from interfaces.llm_client import LLMClient


class GeminiClient(LLMClient):
    """Client for Gemini"""

    def __init__(self):
        api_key = LLMConfig().get_gemini_api_key()
        self._client = genai.Client(api_key=api_key)

    def generate(self, prompt: str) -> None:
        """Excute call Gemini external API

        Args:
            prompt (str): prompt want to send to LLM
        """

        response = self._client.models.generate_content(
            model="gemini-2.5-flash", contents=prompt
        )

        print(f"[Gemini]: {response.text}")
