from app.agents.supervisor_agent import run_prediction
from app.models.schemas import ReactionPredictionRequest, Conditions


def test_supervisor_happy_path():
    req = ReactionPredictionRequest(
        smiles="CC(=O)O.CCO",
        conditions=Conditions(temperature=240, pressure=1.0, solvent="ethanol"),
        user_id="user-1",
        use_rag=True,
    )
    # Use a lightweight in-memory DB is beyond scope; call and ensure structure
    class DummyDB:
        def add(self, *a, **k):
            pass
        def commit(self):
            pass
        def refresh(self, o):
            pass
    db = DummyDB()
    resp = run_prediction(db, req)
    assert resp.get("status") is not None
