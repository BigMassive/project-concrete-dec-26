"""FastAPI synthesis service, local via uvicorn and deployable on Modal."""

from __future__ import annotations

import os
import sys
import time
from collections import defaultdict, deque
from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import Response
from pydantic import BaseModel, Field

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from backend.engine import cache_key, normalize_request, render_pdf, synthesize

RATE_LIMIT = 5
RATE_WINDOW_SECONDS = 3600
_live_hits: dict[str, deque[float]] = defaultdict(deque)


class SynthesizeRequest(BaseModel):
    role: str = "newcomer"
    topics: list[str] = Field(default_factory=list)
    depth: str = "brief"
    question: str = ""


web_app = FastAPI(title="Project Concrete December 26", version="0.1.0")
web_app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


def _client_ip(request: Request) -> str:
    forwarded = request.headers.get("x-forwarded-for")
    if forwarded:
        return forwarded.split(",")[0].strip()
    if request.client and request.client.host:
        return request.client.host
    return "unknown"


def _enforce_live_rate_limit(request: Request, payload: dict[str, Any]) -> None:
    if not os.environ.get("GEMINI_API_KEY", "").strip():
        return
    from backend.engine import _CACHE

    if cache_key(payload) in _CACHE:
        return
    ip = _client_ip(request)
    now = time.time()
    hits = _live_hits[ip]
    while hits and now - hits[0] > RATE_WINDOW_SECONDS:
        hits.popleft()
    if len(hits) >= RATE_LIMIT:
        raise HTTPException(
            status_code=429,
            detail="Live synthesis is limited to 5 uncached requests per hour.",
        )
    hits.append(now)


@web_app.get("/health")
def health() -> dict[str, str]:
    mode = "gemini" if os.environ.get("GEMINI_API_KEY", "").strip() else "offline"
    return {"status": "ok", "mode": mode}


@web_app.post("/synthesize")
def synthesize_endpoint(body: SynthesizeRequest, request: Request) -> dict[str, Any]:
    payload = normalize_request(body.model_dump())
    _enforce_live_rate_limit(request, payload)
    return synthesize(payload)


@web_app.post("/synthesize/pdf")
def synthesize_pdf(body: SynthesizeRequest, request: Request) -> Response:
    payload = normalize_request(body.model_dump())
    _enforce_live_rate_limit(request, payload)
    result = synthesize(payload)
    try:
        pdf = render_pdf(result["markdown"])
    except Exception as exc:  # pragma: no cover - depends on native libs
        raise HTTPException(status_code=500, detail=f"PDF rendering failed: {exc}") from exc
    return Response(
        content=pdf,
        media_type="application/pdf",
        headers={
            "Content-Disposition": 'attachment; filename="project-concrete-dec-26-briefing.pdf"'
        },
    )


def _modal_app():
    import modal

    image = (
        modal.Image.debian_slim(python_version="3.12")
        .apt_install("libpango-1.0-0", "libpangoft2-1.0-0", "libharfbuzz0b", "libffi-dev")
        .pip_install(
            "fastapi",
            "uvicorn",
            "pydantic",
            "pyyaml",
            "markdown",
            "weasyprint",
            "google-genai",
        )
        .add_local_dir(str(ROOT / "docs"), remote_path="/root/docs")
        .add_local_dir(str(ROOT / "backend"), remote_path="/root/backend")
        .add_local_dir(str(ROOT / "tools"), remote_path="/root/tools")
    )
    app = modal.App("project-concrete-dec-26")
    secrets = []
    try:
        secrets.append(modal.Secret.from_name("gemini-api-key"))
    except Exception:
        secrets = []

    function_kwargs = {"image": image, "scaledown_window": 60}
    if secrets:
        function_kwargs["secrets"] = secrets

    @app.function(**function_kwargs)
    @modal.concurrent(max_inputs=20)
    @modal.asgi_app()
    def fastapi_app():
        return web_app

    return app


try:
    app = _modal_app()
except Exception:
    app = None
