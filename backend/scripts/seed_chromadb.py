"""Seed ChromaDB with dummy chemistry data (placeholder)."""
from app.agents.tools import chromadb_tools


def seed():
    # Dummy seed; real implementation would call a ChromaDB client
    samples = [
        {"smiles": "CC(=O)O.CCO", "summary": "Esterification example, 89% yield"},
    ]
    print("Seeded", len(samples))


if __name__ == "__main__":
    seed()
