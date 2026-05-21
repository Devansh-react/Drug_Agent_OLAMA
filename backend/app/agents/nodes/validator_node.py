from app.agents.tools import rdkit_tools


def validate(smiles: str):
    is_valid, err = rdkit_tools.validate_smiles(smiles)
    return is_valid, err
