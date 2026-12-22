"""Refresh the graph, retrieval index, embeddings, and site when ConceptNotes change."""

from __future__ import annotations

import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONCEPT_NOTES_DIR = ROOT / "docs" / "concept-notes"
GRAPH_PATH = ROOT / "docs" / "concept_graph.json"
INDEX_PATH = ROOT / "docs" / "concept_index.json"
EMBEDDINGS_PATH = ROOT / "docs" / "concept_embeddings.json"
VENV_PYTHON = ROOT / ".venv" / "bin" / "python"


def note_fingerprints() -> dict[str, str]:
    fingerprints: dict[str, str] = {}
    if not CONCEPT_NOTES_DIR.is_dir():
        return fingerprints
    for path in sorted(CONCEPT_NOTES_DIR.glob("*.md")):
        fingerprints[path.stem] = hashlib.sha256(path.read_bytes()).hexdigest()
    return fingerprints


def _read_json(path: Path) -> dict:
    if not path.is_file():
        return {}
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {}
    return payload if isinstance(payload, dict) else {}


def corpus_is_current() -> bool:
    fingerprints = note_fingerprints()
    graph = _read_json(GRAPH_PATH)
    index = _read_json(INDEX_PATH)
    graph_ids = set((graph.get("concept_notes") or {}).keys())
    if graph_ids != set(fingerprints):
        return False
    if index.get("corpus_fingerprint") != fingerprints:
        return False
    embeddings = _read_json(EMBEDDINGS_PATH)
    vectors = embeddings.get("vectors") or {}
    hashes = embeddings.get("hashes") or {}
    if EMBEDDINGS_PATH.is_file():
        if set(vectors) != set(fingerprints):
            return False
        if hashes != fingerprints:
            return False
    return True


def _rebuild_graph() -> None:
    from tools.build_graph import GRAPH_PATH as BUILD_GRAPH_PATH
    from tools.build_graph import build_graph

    graph = build_graph()
    BUILD_GRAPH_PATH.write_text(json.dumps(graph, indent=2) + "\n", encoding="utf-8")


def _rebuild_index() -> None:
    from backend.retrieve import INDEX_PATH as RETRIEVE_INDEX_PATH
    from backend.retrieve import build_index_payload, make_corpus

    payload = build_index_payload(make_corpus())
    payload["corpus_fingerprint"] = note_fingerprints()
    RETRIEVE_INDEX_PATH.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")


def _rebuild_embeddings() -> None:
    try:
        import google.genai  # noqa: F401
        from tools.build_index import write_embeddings

        write_embeddings()
        return
    except Exception:
        pass
    if VENV_PYTHON.is_file():
        subprocess.run(
            [str(VENV_PYTHON), str(ROOT / "tools" / "build_index.py"), "--embeddings"],
            check=False,
            cwd=str(ROOT),
        )


def _rebuild_site() -> None:
    from tools.build_site import main as build_site

    build_site()


def ensure_corpus_current() -> bool:
    if corpus_is_current():
        return False
    _rebuild_graph()
    _rebuild_index()
    _rebuild_embeddings()
    _rebuild_site()
    return True
