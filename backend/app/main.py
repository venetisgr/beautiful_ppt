from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes import generate, export, themes, upload
from app.config import settings

app = FastAPI(
    title="Beautiful PPT API",
    description="Transform ideas into beautiful presentations",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.frontend_url, "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(generate.router, prefix="/api/generate", tags=["generate"])
app.include_router(export.router, prefix="/api/export", tags=["export"])
app.include_router(themes.router, prefix="/api/themes", tags=["themes"])
app.include_router(upload.router, prefix="/api/upload", tags=["upload"])


@app.get("/api/health")
async def health():
    return {"status": "ok"}
