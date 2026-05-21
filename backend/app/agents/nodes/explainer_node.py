from app.agents.tools import llm_tools


def explain(state: dict) -> dict:
    context = f"SMILES: {state.get('parsed_smiles')}\nConditions: {state.get('parsed_conditions')}\nPrediction: {state.get('predicted_smiles')}"
    text = llm_tools.call_gemini(context)
    return {"mechanism": text, "yield_notes": "See mechanism.", "safety_notes": "See safety."}
