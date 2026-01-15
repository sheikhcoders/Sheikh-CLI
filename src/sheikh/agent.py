# src/sheikh/agent.py
from sheikh.adapters import openrouter

class DefaultAgent:
    """
    The default agent for the Sheikh CLI.
    """
    def __init__(self):
        self.rules = "You are a helpful assistant."

    def get_response(self, prompt: str) -> str:
        """
        Gets a response from the OpenRouter adapter.
        """
        full_prompt = f"{self.rules}\n\n{prompt}"
        return openrouter.get_response(full_prompt)
