from typing import Tuple, Dict
from app.agents.tools import rdkit_tools


def normalize_smiles(smiles: str) -> str:
    return rdkit_tools.normalize_smiles(smiles)


def validate_smiles(smiles: str) -> Tuple[bool, str]:
    return rdkit_tools.validate_smiles(smiles)


def parse_conditions(conditions: Dict) -> Tuple[bool, Dict]:
    if not conditions:
        return False, {}
    # Simple normalization stub
    return True, conditions
