from fastapi import FastAPI
from app.api import routes
from app.utils.logger import configure_logging

configure_logging()

app = FastAPI(title="Chemical Reaction Prediction API")

app.include_router(routes.router, prefix="/api/v1")

@app.get("/health")
def health():
    return {"status": "ok"}
