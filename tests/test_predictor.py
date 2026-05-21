from app.agents.tools import ollama_tools


def test_call_ollama():
    resp = ollama_tools.call_ollama("dummy prompt")
    assert "product" in resp
