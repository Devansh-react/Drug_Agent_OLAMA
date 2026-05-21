from typing import Optional


def call_gemini(context: str) -> str:
    # Dummy Gemini/LLM wrapper — returns a short explanation
    return (
        "This is an esterification reaction where acetic acid reacts with ethanol in the presence of sulfuric acid catalyst, "
        "leading to ester formation under acid-catalyzed conditions."
    )


def call_openai(prompt: str) -> str:
    return "OpenAI dummy response"
