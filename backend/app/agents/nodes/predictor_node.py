from app.agents.tools import ollama_tools


def predict(smiles: str, conditions: dict, rag_context: str = None) -> dict:
    prompt = f"Predict product for SMILES: {smiles} with conditions: {conditions}\nContext:{rag_context}"
    resp = ollama_tools.call_ollama(prompt)
    # Dummy parser: expect 'Product: <smiles>, Yield: <num>' in response
    product = resp.get("product", "")
    predicted_yield = float(resp.get("yield", 0.0))
    confidence = float(resp.get("confidence", 0.5))
    return {"predicted_smiles": product, "predicted_yield": predicted_yield, "confidence": confidence}
