"""RDKit utilities with safe fallbacks when RDKit isn't installed."""
from typing import Tuple, List
try:
    from rdkit import Chem
except Exception:
    Chem = None


def normalize_smiles(smiles: str) -> str:
    if not smiles:
        return ""
    if Chem:
        mol = Chem.MolFromSmiles(smiles)
        if mol:
            return Chem.MolToSmiles(mol, canonical=True)
        return smiles
    # Fallback: return trimmed
    return smiles.strip()


def validate_smiles(smiles: str) -> Tuple[bool, str]:
    if not smiles:
        return False, "Empty SMILES"
    if Chem:
        mol = Chem.MolFromSmiles(smiles)
        if mol is None:
            return False, "RDKit failed to parse SMILES"
        return True, ""
    # Basic fallback validation
    if any(c.isalpha() for c in smiles):
        return True, ""
    return False, "Invalid SMILES format"


def check_toxicity(smiles: str) -> List[str]:
    # Placeholder toxicity rules. In production, call a proper toxicity model.
    warnings = []
    if not smiles:
        return warnings
    if "Cl" in smiles or "Br" in smiles:
        warnings.append("Contains halogens — consider hazards")
    if "N" in smiles and "O" in smiles:
        warnings.append("Possible nitro-containing compound — check explosivity")
    return warnings
