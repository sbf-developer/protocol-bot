"""FastAPI server for Autist Bot chat."""

from __future__ import annotations

import uuid
from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from autist_bot.pipeline import ChatPipeline

FRONTEND_DIR = Path(__file__).resolve().parents[2] / "frontend" / "dist"

pipeline = ChatPipeline()


class ChatRequest(BaseModel):
    message: str = Field(..., min_length=1, max_length=2000)
    session_id: str | None = None


class ChatResponse(BaseModel):
    friendly: str
    internal: str
    intent: str
    slots: dict
    tone: str
    session_id: str
    turn: int


class ResetRequest(BaseModel):
    session_id: str


def create_app() -> FastAPI:
    app = FastAPI(title="Autist Bot", version="0.1.0", description="Protocol English chat")

    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_methods=["*"],
        allow_headers=["*"],
    )

    @app.get("/api/health")
    async def health() -> dict:
        return {
            "status": "ok",
            "service": "autist-bot",
            "sessions": pipeline.sessions.count(),
        }

    @app.post("/api/chat", response_model=ChatResponse)
    async def chat(req: ChatRequest) -> ChatResponse:
        session_id = req.session_id or str(uuid.uuid4())
        result = pipeline.handle(req.message.strip(), session_id)
        return ChatResponse(
            friendly=result.friendly,
            internal=result.internal,
            intent=result.intent,
            slots=result.slots,
            tone=result.register,
            session_id=result.session_id,
            turn=result.turn,
        )

    @app.post("/api/reset")
    async def reset(req: ResetRequest) -> dict:
        pipeline.reset_session(req.session_id)
        return {"status": "ok", "session_id": req.session_id}

    if FRONTEND_DIR.exists():
        assets_dir = FRONTEND_DIR / "assets"
        if assets_dir.exists():
            app.mount("/assets", StaticFiles(directory=assets_dir), name="assets")

        @app.get("/")
        async def index() -> FileResponse:
            return FileResponse(FRONTEND_DIR / "index.html")

        @app.get("/{path:path}")
        async def spa_fallback(path: str) -> FileResponse:
            if path.startswith("api/"):
                from fastapi import HTTPException
                raise HTTPException(404)
            file = FRONTEND_DIR / path
            if file.is_file():
                return FileResponse(file)
            return FileResponse(FRONTEND_DIR / "index.html")

    return app


app = create_app()
