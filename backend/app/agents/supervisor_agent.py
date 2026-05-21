from datetime import datetime
from uuid import uuid4
from app.agents.nodes import (
    input_parser_node,
    validator_node,
    condition_checker_node,
    rag_retriever_node,
    predictor_node,
    credibility_node,
    safety_node,
    explainer_node,
    storage_node,
)
from app.models import schemas
from app.core.constants import PredictionStatus
from typing import Dict, Any


def run_prediction(db, request: schemas.ReactionPredictionRequest) -> Dict[str, Any]:
    state = {
        "input_smiles": request.smiles,
        "conditions": request.conditions.dict() if request.conditions else {},
        "user_id": request.user_id,
        "retry_count": 0,
    }

    parsed = input_parser_node.parse_smiles(state["input_smiles"])
    state.update(parsed)

    is_valid, err = validator_node.validate(state.get("parsed_smiles"))
    if not is_valid:
        return {"status": PredictionStatus.ERROR, "error_message": err}

    cond_ok, parsed_conditions = condition_checker_node.check(state.get("conditions"))
    state["parsed_conditions"] = parsed_conditions
    if not cond_ok:
        return {"status": PredictionStatus.PARTIAL, "error_message": "Missing required conditions"}

    rag_context = None
    if request.use_rag:
        rag_context = rag_retriever_node.retrieve(state["parsed_smiles"], state["parsed_conditions"])
        state["rag_context"] = rag_context

    pred = predictor_node.predict(state["parsed_smiles"], state["parsed_conditions"], rag_context)
    state.update(pred)

    cred = credibility_node.check(state.get("predicted_smiles"), state)
    state["credibility"] = cred

    safety = safety_node.check(state.get("predicted_smiles"))
    state["safety"] = safety

    expl = explainer_node.explain(state)
    state.update(expl)

    reaction_id = storage_node.store(db, state)

    response = {
        "id": reaction_id,
        "input_smiles": state.get("parsed_smiles"),
        "predicted_product_smiles": state.get("predicted_smiles"),
        "predicted_yield": state.get("predicted_yield", 0.0),
        "confidence_score": state.get("confidence", 0.0),
        "credibility": {
            "is_valid": cred.get("is_valid", False),
            "reason": cred.get("reason"),
            "cross_ref_found": cred.get("cross_ref_found", False),
        },
        "safety": safety,
        "mechanism": state.get("mechanism"),
        "yield_notes": state.get("yield_notes"),
        "safety_notes": state.get("safety_notes"),
        "rag_context": state.get("rag_context"),
        "created_at": datetime.utcnow().isoformat() + "Z",
        "status": PredictionStatus.SUCCESS,
    }

    return response
