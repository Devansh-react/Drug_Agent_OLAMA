from app.agents.tools import rdkit_tools


def test_normalize_smiles():
    s = "CC(=O)O.CCO"
    out = rdkit_tools.normalize_smiles(s)
    assert isinstance(out, str)


def test_validate_smiles():
    ok, err = rdkit_tools.validate_smiles("CCO")
    assert ok
