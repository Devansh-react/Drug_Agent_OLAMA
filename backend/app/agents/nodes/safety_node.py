from app.agents.tools import rdkit_tools


def check(smiles: str) -> dict:
    warnings = rdkit_tools.check_toxicity(smiles)
    blocked = any(["high" in (w or "").lower() for w in warnings])
    toxicity = "high" if blocked else ("medium" if warnings else "low")
    return {"hazard_warnings": warnings, "toxicity_level": toxicity, "blocked": blocked}
