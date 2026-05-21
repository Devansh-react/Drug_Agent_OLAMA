from typing import List, Dict


def query_chromadb(smiles: str, conditions: dict, top_k: int = 3) -> List[Dict]:
    # Dummy implementation returning fake similar reactions
    return [
        {"id": "r1", "summary": f"Similar reaction: {smiles} + EtOH → EtAc at 250°C, 1 atm → 89% yield"},
        {"id": "r2", "summary": f"Reported: {smiles} reacts under acid catalysis to give ester."},
    ][:top_k]


def find_by_smiles(smiles: str) -> List[Dict]:
    # Dummy: pretend we found one if specific pattern
    if "CC(=O)O" in smiles:
        return [{"id": "r1", "smiles": smiles}]
    return []
