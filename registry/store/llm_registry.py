from interfaces.llm_client import LLMClient


class LLMRegisty:
    """Store all LLM clients class"""

    _clients = {}

    @classmethod
    def register(self, name: str, client: LLMClient) -> None:
        """Register new LLM client instance to store

        Args:
            name (str): client name, using for key to get client
            client (LLMClient): object LLM client
        """
        self._clients[name] = client

    @classmethod
    def get_client(self, name: str) -> LLMClient | None:
        """Get client form store

        Args:
            name (str): name of client want to get

        Returns:
            LLMClient | None: Return LLMClient if have or None
        """
        client = self._clients[name]
        return client if client else None
