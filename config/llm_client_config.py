import os


class LLMConfigMeta(type):
    """Singleton metaclass"""

    _instance = {}

    def __call__(self, *arg, **kwargs):
        if self not in self._instance:
            instance = super().__call__(*arg, **kwargs)
            self._instance[self] = instance
        return self._instance[self]


class LLMConfig(metaclass=LLMConfigMeta):
    """Singleton to get LLM config environment"""

    _env = {}

    def __init__(self):
        env_config = {
            "openai_api_key": os.getenv("OPENAI_API_KEY"),
            "gemini_api_key": os.getenv("GEMINI_API_KEY"),
            "claude_api_key": os.getenv("CLAUDE_API_KEY"),
        }
        self._env = env_config

    def get_openai_api_key(self) -> str:
        """Get openai api key

        Returns:
            str: openai api key
        """

        return self._env["openai_api_key"]

    def get_gemini_api_key(self) -> str:
        """Get gemini api key

        Returns:
            str: gemini api key
        """

        return self._env["gemini_api_key"]

    def get_claude_api_key(self) -> str:
        """Get claude api key

        Returns:
            str: claude api key
        """

        return self._env["claude_api_key"]
