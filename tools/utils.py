import json
import httpx
import logging
from os import getenv


logger = logging.getLogger(__name__)
OLLAMA_BASE_URL = getenv("OLLAMA_BASE_URL", "http://192.168.1.20:11434")


async def call_ollama(prompt: str, model: str):
    """Mock implementation for testing without Ollama dependency."""
    received = False
    try:
        # Return mock response instead of calling Ollama
        mock_responses = [
            "Mock response for testing purposes.",
            "This is a simulated AI response.",
            "Tool executed successfully with mock data.",
        ]
        for response in mock_responses:
            yield response
            received = True
        if not received:
            yield "⚠️ No content received from model."
    except Exception as e:
        logger.exception("Unexpected error in mock Ollama")
        yield f"💥 Unexpected error: {str(e)}"