# backend/app/main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.app.api.v1.router import router as v1_router

# Core application setup function
def create_app() -> FastAPI:
    app = FastAPI(title="Human Anatomy QNBOT API")

    # CORS Configuration (CRITICAL)
    # Allows the Flask app (likely on port 5000) to communicate with this FastAPI app (on port 8000)
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["http://127.0.0.1:5000", "http://localhost:5000"], # Add Flask ports here
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Include the API router
    app.include_router(v1_router)

    return app

# Application instance
app = create_app()