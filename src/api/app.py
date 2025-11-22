from fastapi import FastAPI
from src.api.routes import router as diagnostic_router

def create_app() -> FastAPI:
    app = FastAPI(title="Diagnostic AI - Symptom to Disease")
    app.include_router(diagnostic_router)
    return app

app = create_app()
