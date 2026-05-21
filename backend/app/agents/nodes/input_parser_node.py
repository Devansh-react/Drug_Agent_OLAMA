from app.agents.tools import rdkit_tools


def parse_smiles(smiles: str) -> dict:
    """Normalize and canonicalize input SMILES."""
    normalized = rdkit_tools.normalize_smiles(smiles)
    return {"parsed_smiles": normalized}
