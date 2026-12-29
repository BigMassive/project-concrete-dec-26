#!/usr/bin/env python3
"""Check graph-native retrieval on the current corpus and a 100x stand-in."""

from __future__ import annotations

import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from backend.retrieve import (  # noqa: E402
    MAX_SELECTED,
    load_corpus,
    make_corpus,
    retrieve,
)


CASES = (
    {
        "question": "Can Alice change Helen's document?",
        "must_include": {"helen-alice", "principal", "authority", "content-head"},
    },
    {
        "question": "Who is allowed to update a name?",
        "must_include": {"authority", "did", "content-head"},
    },
    {
        "question": "May Alice advance Helen's information object?",
        "must_include": {"helen-alice", "authority", "info-object", "content-head"},
    },
    {
        "question": "What is a Wendy-link?",
        "must_include": {"wendy-link"},
    },
    {
        "question": "How does this documentation work?",
        "must_include": {"documentation"},
    },
    {
        "question": "Who may alter what Helen wrote?",
        "must_include": {"helen-alice", "authority", "content-head"},
    },
)


def fail(message: str) -> None:
    raise SystemExit(f"test_retrieve failed: {message}")


def check_cases(corpus) -> None:
    for case in CASES:
        result = retrieve(case["question"], corpus=corpus)
        selected = set(result["concept_notes"])
        missing = case["must_include"] - selected
        if missing:
            fail(
                f"{case['question']!r} missed {sorted(missing)}; "
                f"seeds={result['seeds']} notes={result['concept_notes']}"
            )
        if len(result["concept_notes"]) > MAX_SELECTED:
            fail(f"{case['question']!r} selected {len(result['concept_notes'])} notes")
        print(f"ok: {case['question']}")
        print(f"    seeds: {', '.join(result['seeds'])}")
        print(f"    notes: {', '.join(result['concept_notes'])}")


def check_scale(base) -> None:
    graph = {
        "generated_at": base.graph["generated_at"],
        "concept_note_count": 0,
        "order": list(base.graph["order"]),
        "concept_notes": dict(base.graph["concept_notes"]),
    }
    bodies = dict(base.bodies)
    for index in range(2475):
        note_id = f"standin-{index:04d}"
        graph["order"].append(note_id)
        graph["concept_notes"][note_id] = {
            "id": note_id,
            "title": f"Stand-in {index:04d}",
            "layer": "node-track",
            "prerequisites": ["concrete"],
            "conformance_tiers": ["paper"],
            "lean4_modules": [],
            "example_scene": "helen-alice",
            "path": f"docs/concept-notes/{note_id}.md",
        }
        bodies[note_id] = (
            f"# Stand-in {index:04d}\n\n"
            f"> **Concept Primer.** Stand-in note {index:04d} for scale testing.\n\n"
            "This placeholder is not a CONCRETE claim.\n"
        )
    graph["concept_note_count"] = len(graph["concept_notes"])
    corpus = make_corpus(graph=graph, bodies=bodies, overviews=base.overviews, embeddings={})
    started = time.perf_counter()
    result = retrieve("Can Alice change Helen's document?", corpus=corpus)
    elapsed = time.perf_counter() - started
    selected = set(result["concept_notes"])
    missing = {"helen-alice", "authority", "content-head"} - selected
    if missing:
        fail(f"100x stand-in missed {sorted(missing)}; notes={result['concept_notes']}")
    if len(result["concept_notes"]) > MAX_SELECTED:
        fail(f"100x stand-in selected {len(result['concept_notes'])} notes")
    if any(note_id.startswith("standin-") for note_id in result["concept_notes"]):
        fail("100x stand-in leaked placeholder notes into the walk")
    if elapsed > 2.0:
        fail(f"100x stand-in retrieve took {elapsed:.3f}s")
    # Keep a hard ceiling so a later corpus can still be walked interactively.
    if elapsed > 1.0:
        print(f"note: 100x stand-in retrieve took {elapsed:.3f}s")
    print(f"ok: 100x stand-in retrieve in {elapsed:.3f}s with {corpus.graph['concept_note_count']} notes")


def check_auto_sync() -> None:
    note_path = ROOT / "docs" / "concept-notes" / "zz-sync-test.md"
    note_path.write_text(
        "\n".join(
            [
                "---",
                "id: zz-sync-test",
                "title: Sync test",
                "layer: node-track",
                "prerequisites: [concrete]",
                "conformance_tiers: [paper]",
                "lean4_modules: []",
                "example_scene: helen-alice",
                "---",
                "",
                "# Sync test",
                "",
                "> **Concept Primer.** Temporary note used to test automatic corpus refresh.",
                "",
                "This placeholder is not a CONCRETE claim.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    try:
        corpus = load_corpus(refresh=True)
        if "zz-sync-test" not in corpus.graph["concept_notes"]:
            fail("automatic refresh missed a new ConceptNote")
        result = retrieve("What is the Sync test note?", corpus=corpus)
        if "zz-sync-test" not in result["concept_notes"] and "zz-sync-test" not in result["seeds"]:
            fail(f"automatic refresh did not retrieve the new note; seeds={result['seeds']}")
        print("ok: automatic refresh picked up a new ConceptNote")
    finally:
        if note_path.exists():
            note_path.unlink()
        load_corpus(refresh=True)
        graph = json.loads((ROOT / "docs" / "concept_graph.json").read_text(encoding="utf-8"))
        if "zz-sync-test" in graph.get("concept_notes", {}):
            fail("automatic refresh left the temporary ConceptNote in the graph")
        print("ok: automatic refresh removed the temporary ConceptNote")


def main() -> int:
    corpus = load_corpus(refresh=True)
    check_cases(corpus)
    check_scale(corpus)
    check_auto_sync()
    print("test_retrieve: all checks passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
