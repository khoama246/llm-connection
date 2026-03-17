from registy.llm_clients.claude_client import ClaudeClient
from registy.llm_clients.gemini_client import GeminiClient
from registy.llm_clients.openai_client import OpenClient
from registy.store.llm_registry import LLMRegisty
from utils.constant import CLAUDE_LLM_CLIENT, GEMINI_LLM_CLIENT, OPENAI_LLM_CLIENT
from dotenv import load_dotenv


def init_llm_clients() -> LLMRegisty:
    load_dotenv()
    llm_store = LLMRegisty()
    llm_store.register(OPENAI_LLM_CLIENT, OpenClient())
    llm_store.register(GEMINI_LLM_CLIENT, GeminiClient())
    llm_store.register(CLAUDE_LLM_CLIENT, ClaudeClient())
    return llm_store


def main():
    try:
        llm_store = init_llm_clients()
        prompt = str(input("Input your prompt: "))
        llm_store.get_client(OPENAI_LLM_CLIENT).generate(prompt)
        llm_store.get_client(GEMINI_LLM_CLIENT).generate(prompt)
        llm_store.get_client(CLAUDE_LLM_CLIENT).generate(prompt)
    except Exception as e:
        print(f"[ERROR]: {e}")


if __name__ == "__main__":
    main()
