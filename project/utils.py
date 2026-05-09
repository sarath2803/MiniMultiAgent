import logging
from typing import Dict, Any
from langchain_openai import ChatOpenAI
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Logging setup
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class LLMWrapper:
    """Simple LLM wrapper for OpenAI API."""

    def __init__(self, temperature: float = 0.7):
        self.llm = ChatOpenAI(
            api_key=os.getenv("OPENAI_API_KEY"),
            temperature=temperature,
            max_retries=3
        )

    def invoke(self, prompt: str) -> str:
        """Invoke the LLM with a prompt and return the response."""
        try:
            response = self.llm.invoke(prompt)
            return response.content
        except Exception as e:
            logger.error(f"LLM invocation failed: {e}")
            raise

    def generate_structured_output(self, prompt: str, schema: Dict[str, Any]) -> Dict[str, Any]:
        """Generate structured output using JSON mode or Pydantic."""
        # For simplicity, using invoke and assuming JSON output
        # In production, use structured output features
        full_prompt = f"{prompt}\n\nRespond with valid JSON matching this schema: {schema}"
        response = self.invoke(full_prompt)
        # Parse JSON - in real implementation, handle parsing properly
        import json
        try:
            return json.loads(response)
        except json.JSONDecodeError:
            logger.warning("Invalid JSON response, retrying...")
            # Simple retry
            response = self.invoke(full_prompt)
            return json.loads(response)