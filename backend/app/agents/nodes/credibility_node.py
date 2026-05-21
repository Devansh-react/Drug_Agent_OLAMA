from app.agents.tools import rdkit_tools, chromadb_tools


def check(predicted_smiles: str, state: dict) -> dict:
    is_valid, err = rdkit_tools.validate_smiles(predicted_smiles)
    cross_ref = False
    try:
        found = chromadb_tools.find_by_smiles(predicted_smiles)
        cross_ref = len(found) > 0
    except Exception:
        cross_ref = False
    reason = err if not is_valid else ("Found similar reactions" if cross_ref else "No cross-ref found")
    return {"is_valid": is_valid, "reason": reason, "cross_ref_found": cross_ref}
