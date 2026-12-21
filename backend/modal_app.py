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

LOCAL_ROOT = Path(__file__).resolve().parents[1]
REMOTE_ROOT = Path("/opt/concrete")
ROOT = REMOTE_ROOT if (REMOTE_ROOT / "backend").is_dir() else LOCAL_ROOT
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from backend.engine import cache_key, gemini_key, normalize_request, render_pdf, synthesize

RATE_LIMIT = 5
RATE_WINDOW_SECONDS = 3600
_live_hits: dict[str, deque[float]] = defaultdict(deque)


class SynthesizeRequest(BaseModel):
    topics: list[str] = Field(default_factory=list)
    depth: str = "brief"
    prompt: str = ""
    question: str = ""


web_app = FastAPI(title="Project CONCRETE (December 26 Prototype)", version="0.1.0")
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
    if not gemini_key():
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
    mode = "gemini" if gemini_key() else "offline"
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


try:
    import modal
except ImportError:
    modal = None
    app = None
else:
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
        .add_local_dir(str(LOCAL_ROOT / "docs"), remote_path="/opt/concrete/docs", copy=True)
        .add_local_dir(str(LOCAL_ROOT / "backend"), remote_path="/opt/concrete/backend", copy=True)
        .add_local_dir(str(LOCAL_ROOT / "tools"), remote_path="/opt/concrete/tools", copy=True)
        .add_local_file(
            str(LOCAL_ROOT / "ARCHITECTURE_CHARTER.md"),
            remote_path="/opt/concrete/ARCHITECTURE_CHARTER.md",
            copy=True,
        )
        .add_local_file(
            str(LOCAL_ROOT / "RUNNING_EXAMPLE.md"),
            remote_path="/opt/concrete/RUNNING_EXAMPLE.md",
            copy=True,
        )
    )
    app = modal.App("project-concrete-dec-26")
    secrets = []
    try:
        gemini_secret = modal.Secret.from_name("gemini-api-key")
        gemini_secret.hydrate()
        secrets.append(gemini_secret)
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
