#!/usr/bin/env python3
"""Parse ConceptNote frontmatter, validate the prerequisite DAG, write docs/concept_graph.json."""

from __future__ import annotations

import json
import sys
from datetime import datetime, timezone
from pathlib import Path

try:
    import yaml
except ImportError as exc:  # pragma: no cover
    raise SystemExit("PyYAML is required: pip install pyyaml") from exc

ROOT = Path(__file__).resolve().parents[1]
CONCEPT_NOTES_DIR = ROOT / "docs" / "concept-notes"
GRAPH_PATH = ROOT / "docs" / "concept_graph.json"

REQUIRED_FIELDS = (
    "id",
    "title",
    "layer",
    "prerequisites",
    "conformance_tiers",
    "lean4_modules",
    "example_scene",
)

LAYER_ORDER = {
    "programme": 1,
    "names": 2,
    "objects": 3,
    "authority": 4,
    "conceptual": 5,
    "scene": 6,
    "node-track": 7,
}

STABILITY_LEVELS = ("musing", "candidate", "core")
DEFAULT_STABILITY = "candidate"


def parse_stability(path: Path, meta: dict) -> tuple[str, str | None]:
    if "stability" not in meta or meta["stability"] in (None, ""):
        warning = (
            f"{path.name}: stability omitted; defaulting to {DEFAULT_STABILITY!r}"
        )
        return DEFAULT_STABILITY, warning
    stability = str(meta["stability"])
    if stability not in STABILITY_LEVELS:
        allowed = ", ".join(STABILITY_LEVELS)
        raise ValueError(
            f"{path.name}: unknown stability {stability!r}; allowed values: {allowed}"
        )
    return stability, None


def parse_concept_note(path: Path) -> tuple[dict, str | None]:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        raise ValueError(f"{path.name}: missing YAML frontmatter")
    parts = text.split("---", 2)
    if len(parts) < 3:
        raise ValueError(f"{path.name}: unterminated YAML frontmatter")
    meta = yaml.safe_load(parts[1]) or {}
    if not isinstance(meta, dict):
        raise ValueError(f"{path.name}: frontmatter must be a mapping")
    missing = [field for field in REQUIRED_FIELDS if field not in meta]
    if missing:
        raise ValueError(f"{path.name}: missing fields {missing}")
    body = parts[2].strip()
    note_id = str(meta["id"])
    if path.stem != note_id:
        raise ValueError(f"{path.name}: filename stem must match id {note_id!r}")
    stability, warning = parse_stability(path, meta)
    return {
        "id": note_id,
        "title": str(meta["title"]),
        "layer": str(meta["layer"]),
        "prerequisites": list(meta["prerequisites"] or []),
        "conformance_tiers": list(meta["conformance_tiers"] or []),
        "lean4_modules": list(meta["lean4_modules"] or []),
        "example_scene": str(meta["example_scene"]),
        "stability": stability,
        "path": f"docs/concept-notes/{path.name}",
        "body": body,
    }, warning


def detect_cycle(notes: dict[str, dict]) -> list[str] | None:
    visiting: set[str] = set()
    visited: set[str] = set()
    stack: list[str] = []

    def walk(node: str) -> list[str] | None:
        visiting.add(node)
        stack.append(node)
        for pred in notes[node]["prerequisites"]:
            if pred in visiting:
                cycle_start = stack.index(pred)
                return stack[cycle_start:] + [pred]
            if pred not in visited:
                found = walk(pred)
                if found:
                    return found
        visiting.remove(node)
        stack.pop()
        visited.add(node)
        return None

    for note_id in notes:
        if note_id not in visited:
            found = walk(note_id)
            if found:
                return found
    return None


def topological_order(notes: dict[str, dict]) -> list[str]:
    incoming = {note_id: 0 for note_id in notes}
    for note in notes.values():
        for pred in note["prerequisites"]:
            incoming[note["id"]] += 1
    ready = sorted(note_id for note_id, count in incoming.items() if count == 0)
    order: list[str] = []
    dependents: dict[str, list[str]] = {note_id: [] for note_id in notes}
    for note in notes.values():
        for pred in note["prerequisites"]:
            dependents[pred].append(note["id"])
    while ready:
        node = ready.pop(0)
        order.append(node)
        for child in sorted(dependents[node]):
            incoming[child] -= 1
            if incoming[child] == 0:
                ready.append(child)
                ready.sort()
    if len(order) != len(notes):
        raise ValueError("topological sort failed; graph is cyclic")
    return order


def build_graph() -> dict:
    if not CONCEPT_NOTES_DIR.is_dir():
        raise FileNotFoundError(f"missing ConceptNotes directory: {CONCEPT_NOTES_DIR}")
    notes: dict[str, dict] = {}
    warnings: list[str] = []
    for path in sorted(CONCEPT_NOTES_DIR.glob("*.md")):
        note, warning = parse_concept_note(path)
        if warning:
            warnings.append(warning)
        if note["id"] in notes:
            raise ValueError(f"duplicate ConceptNote id {note['id']}")
        notes[note["id"]] = note

    for warning in warnings:
        print(f"warning: {warning}", file=sys.stderr)

    for note in notes.values():
        layer = note["layer"]
        if layer not in LAYER_ORDER:
            raise ValueError(f"{note['id']}: unknown layer {layer!r}")
        for pred in note["prerequisites"]:
            if pred not in notes:
                raise ValueError(f"{note['id']}: unknown prerequisite {pred!r}")
            pred_layer = notes[pred]["layer"]
            if pred_layer not in LAYER_ORDER:
                raise ValueError(f"{pred}: unknown layer {pred_layer!r}")
            if LAYER_ORDER[pred_layer] > LAYER_ORDER[layer]:
                raise ValueError(
                    f"{note['id']}: prerequisite {pred!r} is in a layer listed after {layer!r}"
                )
            if note["stability"] == "core" and notes[pred]["stability"] == "musing":
                raise ValueError(
                    f"{note['id']}: core note cannot depend on musing prerequisite {pred!r}"
                )

    cycle = detect_cycle(notes)
    if cycle:
        raise ValueError("dependency cycle: " + " -> ".join(cycle))

    order = topological_order(notes)
    public_notes = {}
    for note_id, note in notes.items():
        public = dict(note)
        public.pop("body", None)
        public_notes[note_id] = public

    return {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "concept_note_count": len(public_notes),
        "order": order,
        "concept_notes": public_notes,
    }


def main() -> int:
    try:
        graph = build_graph()
    except (OSError, ValueError) as exc:
        print(f"build_graph failed: {exc}", file=sys.stderr)
        return 1
    GRAPH_PATH.write_text(json.dumps(graph, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {GRAPH_PATH.relative_to(ROOT)} ({graph['concept_note_count']} ConceptNotes)")
    print("order: " + ", ".join(graph["order"]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
