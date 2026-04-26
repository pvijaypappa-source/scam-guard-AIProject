"""
LLM Client for interacting with Google Generative AI (Gemini).
"""
import google.genai as genai
from config import GEMNI_API_KEY, DEFAULT_MODEL, MAX_RETRIES
from utils import get_logger

logger = get_logger(__name__)


class GeminiClient:
    """Client for interacting with Google Gemini API."""
    
    def __init__(self, api_key: str = None, model: str = DEFAULT_MODEL):
        """
        Initialize the Gemini client.
        
        Args:
            api_key: Google Gemini API key (defaults to config)
            model: Model name to use (defaults to config)
        """
        self.api_key = api_key or GEMNI_API_KEY
        self.model = model
        self.max_retries = MAX_RETRIES
        
        if not self.api_key:
            raise ValueError("GEMINI_API_KEY not found in environment or config")
        
        self.client = genai.Client(api_key=self.api_key)
        logger.info(f"Initialized Gemini client with model: {self.model}")
    
    def generate(self, prompt: str) -> str:
        """
        Generate a response from the Gemini API.
        
        Args:
            prompt: The prompt to send to the model
            
        Returns:
            The generated response text
            
        Raises:
            Exception: If all retries are exhausted
        """
        for attempt in range(self.max_retries):
            try:
                logger.info(f"Calling Gemini API (attempt {attempt + 1}/{self.max_retries})")
                response = self.client.models.generate_content(
                    model=self.model,
                    contents=prompt
                )
                logger.info(f"Successfully received response from Gemini API")
                return response.text
            except Exception as e:
                logger.warning(f"API call failed on attempt {attempt + 1}: {str(e)}")
                if attempt == self.max_retries - 1:
                    logger.error(f"All {self.max_retries} retries exhausted")
                    raise
        
        return ""
