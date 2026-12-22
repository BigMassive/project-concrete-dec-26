#!/usr/bin/env python3
"""Write the ConceptNote retrieval index, and embeddings when a key is available."""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from backend.retrieve import (  # noqa: E402
    EMBEDDING_DIMENSIONS,
    EMBEDDING_MODEL,
    EMBEDDINGS_PATH,
    INDEX_PATH,
    build_index_payload,
    primer_of,
)


def write_index() -> dict:
    from backend.sync import note_fingerprints

    payload = build_index_payload()
    payload["corpus_fingerprint"] = note_fingerprints()
    INDEX_PATH.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {INDEX_PATH.relative_to(ROOT)} ({payload['concept_note_count']} ConceptNotes)")
    return payload


def note_embed_text(corpus, note_id: str) -> str:
    note = corpus.note(note_id)
    return "\n".join(
        [
            note["title"],
            note_id,
            primer_of(corpus.body(note_id)),
            corpus.body(note_id),
        ]
    )


def note_hash(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def load_existing_embeddings() -> dict:
    if not EMBEDDINGS_PATH.is_file():
        return {}
    try:
        payload = json.loads(EMBEDDINGS_PATH.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {}
    if payload.get("model") != EMBEDDING_MODEL:
        return {}
    if int(payload.get("dimensions") or 0) != EMBEDDING_DIMENSIONS:
        return {}
    return payload


def write_embeddings(*, force: bool = False) -> int:
    from backend.engine import embed_texts, gemini_key

    if not gemini_key():
        print("no GEMINI_API_KEY outside the repository; skipped embeddings")
        return 0
    from backend.retrieve import make_corpus
    from backend.sync import note_fingerprints

    corpus = make_corpus()
    existing = {} if force else load_existing_embeddings()
    old_vectors = existing.get("vectors") or {}
    old_hashes = existing.get("hashes") or {}
    file_fingerprints = note_fingerprints()
    note_ids = list(corpus.graph["order"])
    vectors: dict[str, list[float]] = {}
    hashes: dict[str, str] = {}
    reused = 0
    built = 0
    for index, note_id in enumerate(note_ids, start=1):
        text = note_embed_text(corpus, note_id)
        digest = file_fingerprints.get(note_id) or note_hash(text)
        hashes[note_id] = digest
        cached = old_vectors.get(note_id)
        if (
            not force
            and isinstance(cached, list)
            and len(cached) == EMBEDDING_DIMENSIONS
            and old_hashes.get(note_id) == digest
        ):
            vectors[note_id] = [float(value) for value in cached]
            reused += 1
            continue
        print(f"embedding {index}/{len(note_ids)} {note_id}")
        built_vectors = embed_texts([text])
        if not built_vectors:
            raise RuntimeError(f"embedding failed for {note_id}")
        vectors[note_id] = [round(value, 6) for value in built_vectors[0]]
        built += 1
    payload = {
        "model": EMBEDDING_MODEL,
        "dimensions": EMBEDDING_DIMENSIONS,
        "hashes": hashes,
        "vectors": vectors,
    }
    EMBEDDINGS_PATH.write_text(json.dumps(payload) + "\n", encoding="utf-8")
    print(
        f"wrote {EMBEDDINGS_PATH.relative_to(ROOT)} "
        f"({len(note_ids)} vectors, {built} rebuilt, {reused} reused)"
    )
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Build the ConceptNote retrieval index.")
    parser.add_argument(
        "--embeddings",
        action="store_true",
        help="Also write Gemini embeddings when a key is available outside the repository.",
    )
    parser.add_argument(
        "--force-embeddings",
        action="store_true",
        help="Rebuild every embedding, even when a ConceptNote hash is unchanged.",
    )
    args = parser.parse_args()
    try:
        write_index()
        if args.embeddings or args.force_embeddings:
            return write_embeddings(force=args.force_embeddings)
    except (OSError, RuntimeError, ValueError) as exc:
        print(f"build_index failed: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
