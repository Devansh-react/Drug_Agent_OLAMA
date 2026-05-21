REQUIRED_FIELDS = ["temperature", "pressure", "solvent"]


def check(conditions: dict):
    """Ensure required conditions exist and normalize where necessary."""
    if conditions is None:
        return False, {}
    missing = [f for f in REQUIRED_FIELDS if conditions.get(f) is None]
    if missing:
        return False, conditions
    # basic normalization (placeholder)
    parsed = dict(conditions)
    if isinstance(parsed.get("temperature"), str):
        try:
            parsed["temperature"] = int(parsed["temperature"])
        except Exception:
            pass
    return True, parsed
