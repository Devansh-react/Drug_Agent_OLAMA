from app.agents.tools import chromadb_tools


def retrieve(smiles: str, conditions: dict):
    """Query ChromaDB for similar reactions and return a text summary."""
    try:
        results = chromadb_tools.query_chromadb(smiles, conditions, top_k=3)
        summary = "\n".join([r.get("summary") for r in results])
        return summary
    except Exception:
        return ""
