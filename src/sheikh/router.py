# src/sheikh/router.py
from sheikh.agent import DefaultAgent

class AgentRouter:
    """
    Routes prompts to the appropriate agent.
    """
    def __init__(self):
        self.default_agent = DefaultAgent()

    def get_response(self, prompt: str) -> str:
        """
        Gets a response from the default agent.
        """
        return self.default_agent.get_response(prompt)
