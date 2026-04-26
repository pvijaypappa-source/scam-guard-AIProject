"""
LLM Executor for running the scam detection pipeline.
"""
from llm.client import GeminiClient
from utils import get_logger

logger = get_logger(__name__)


class LLMExecutor:
    """Executes LLM calls for the scam detection pipeline."""
    
    def __init__(self):
        """Initialize the LLM executor with a Gemini client."""
        self.client = GeminiClient()
        logger.info("Initialized LLMExecutor")
    
    def execute(self, prompt: str) -> str:
        """
        Execute the LLM with the given prompt.
        
        Args:
            prompt: The prompt to send to the LLM
            
        Returns:
            The raw LLM response text
        """
        logger.info(f"Executing LLM with prompt length: {len(prompt)}")
        response = self.client.generate(prompt)
        logger.info(f"Received LLM response of length: {len(response)}")
        return response
