from app.database import crud
from app.database.connection import get_redis_client
import json


def store(db, state: dict):
    # Save to PostgreSQL
    rid = crud.save_reaction(
        db,
        state.get("user_id"),
        state.get("parsed_smiles"),
        state.get("parsed_conditions"),
        state.get("predicted_smiles"),
        state.get("predicted_yield", 0.0),
        state.get("confidence", 0.0),
        state.get("mechanism", ""),
        status="success",
    )

    # Cache in Redis (best-effort)
    try:
        r = get_redis_client()
        if r:
            key = f"reaction:{state.get('user_id')}:{state.get('parsed_smiles')}"
            r.set(key, json.dumps(state), ex=24 * 3600)
    except Exception:
        pass

    return rid
