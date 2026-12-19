#!/usr/bin/env python3
"""Parse brick frontmatter, validate the prerequisite DAG, write docs/concept_graph.json."""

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
BRICKS_DIR = ROOT / "docs" / "bricks"
GRAPH_PATH = ROOT / "docs" / "concept_graph.json"

REQUIRED_FIELDS = (
    "id",
    "title",
    "layer",
    "audiences",
    "prerequisites",
    "conformance_tiers",
    "lean4_modules",
    "example_scene",
)


def parse_brick(path: Path) -> dict:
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
    brick_id = str(meta["id"])
    if path.stem != brick_id:
        raise ValueError(f"{path.name}: filename stem must match id {brick_id!r}")
    return {
        "id": brick_id,
        "title": str(meta["title"]),
        "layer": str(meta["layer"]),
        "audiences": list(meta["audiences"] or []),
        "prerequisites": list(meta["prerequisites"] or []),
        "conformance_tiers": list(meta["conformance_tiers"] or []),
        "lean4_modules": list(meta["lean4_modules"] or []),
        "example_scene": str(meta["example_scene"]),
        "path": f"docs/bricks/{path.name}",
        "body": body,
    }


def detect_cycle(bricks: dict[str, dict]) -> list[str] | None:
    visiting: set[str] = set()
    visited: set[str] = set()
    stack: list[str] = []

    def walk(node: str) -> list[str] | None:
        visiting.add(node)
        stack.append(node)
        for pred in bricks[node]["prerequisites"]:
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

    for brick_id in bricks:
        if brick_id not in visited:
            found = walk(brick_id)
            if found:
                return found
    return None


def topological_order(bricks: dict[str, dict]) -> list[str]:
    incoming = {brick_id: 0 for brick_id in bricks}
    for brick in bricks.values():
        for pred in brick["prerequisites"]:
            incoming[brick["id"]] += 1
    ready = sorted(brick_id for brick_id, count in incoming.items() if count == 0)
    order: list[str] = []
    dependents: dict[str, list[str]] = {brick_id: [] for brick_id in bricks}
    for brick in bricks.values():
        for pred in brick["prerequisites"]:
            dependents[pred].append(brick["id"])
    while ready:
        node = ready.pop(0)
        order.append(node)
        for child in sorted(dependents[node]):
            incoming[child] -= 1
            if incoming[child] == 0:
                ready.append(child)
                ready.sort()
    if len(order) != len(bricks):
        raise ValueError("topological sort failed; graph is cyclic")
    return order


def build_graph() -> dict:
    if not BRICKS_DIR.is_dir():
        raise FileNotFoundError(f"missing bricks directory: {BRICKS_DIR}")
    bricks: dict[str, dict] = {}
    for path in sorted(BRICKS_DIR.glob("*.md")):
        brick = parse_brick(path)
        if brick["id"] in bricks:
            raise ValueError(f"duplicate brick id {brick['id']}")
        bricks[brick["id"]] = brick

    for brick in bricks.values():
        for pred in brick["prerequisites"]:
            if pred not in bricks:
                raise ValueError(f"{brick['id']}: unknown prerequisite {pred!r}")

    cycle = detect_cycle(bricks)
    if cycle:
        raise ValueError("dependency cycle: " + " -> ".join(cycle))

    order = topological_order(bricks)
    public_bricks = {}
    for brick_id, brick in bricks.items():
        public = dict(brick)
        public.pop("body", None)
        public_bricks[brick_id] = public

    return {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "brick_count": len(public_bricks),
        "order": order,
        "bricks": public_bricks,
    }


def main() -> int:
    try:
        graph = build_graph()
    except (OSError, ValueError) as exc:
        print(f"build_graph failed: {exc}", file=sys.stderr)
        return 1
    GRAPH_PATH.write_text(json.dumps(graph, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {GRAPH_PATH.relative_to(ROOT)} ({graph['brick_count']} bricks)")
    print("order: " + ", ".join(graph["order"]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
