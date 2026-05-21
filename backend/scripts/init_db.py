"""Script to initialize the PostgreSQL database tables."""
from app.database.connection import engine
from app.models.database import Base


def init_db():
    Base.metadata.create_all(bind=engine)


if __name__ == "__main__":
    init_db()
    print("Database initialized")
