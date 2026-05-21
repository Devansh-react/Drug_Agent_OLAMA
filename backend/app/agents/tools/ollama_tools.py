import requests
from app.config import settings
from typing import Dict


def call_ollama(prompt: str) -> Dict:
    """Dummy Ollama wrapper. In prod, call Ollama HTTP API.

    Returns a dict with keys: product, yield, confidence
    """
    # Dummy parsing: return a fixed product and stats
    return {"product": "CC(=O)OCC", "yield": 87.5, "confidence": 0.92}
