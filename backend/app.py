from fastapi import FastAPI

from backend.routes import router

app = FastAPI(
    title="HireWise AI",
    description="AI Career Intelligence Platform",
    version="1.0.0"
)

app.include_router(router)