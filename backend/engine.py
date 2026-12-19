"""Resolve concept bricks and synthesise a Markdown briefing."""

from __future__ import annotations

import hashlib
import json
import os
import re
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
GRAPH_PATH = ROOT / "docs" / "concept_graph.json"
BRICKS_DIR = ROOT / "docs" / "bricks"
LENSES_DIR = ROOT / "docs" / "lenses"

VALID_DEPTHS = ("brief", "deep", "spec")
VALID_ROLES = (
    "newcomer",
    "architect",
    "operator",
    "formalist",
    "security",
    "implementer",
)

TOPIC_ALIASES = {
    "concrete": "concrete",
    "programme": "concrete",
    "ground-truth": "ground-truth",
    "ground": "ground-truth",
    "truth": "ground-truth",
    "lab": "lab-harness",
    "harness": "lab-harness",
    "lab-harness": "lab-harness",
    "did": "did",
    "name": "did",
    "principal": "principal",
    "key": "principal",
    "circle": "circle-of-trust",
    "cot": "circle-of-trust",
    "circle-of-trust": "circle-of-trust",
    "info": "info-object",
    "information": "info-object",
    "info-object": "info-object",
    "data": "data-object",
    "data-object": "data-object",
    "contenthead": "content-head",
    "head": "content-head",
    "content-head": "content-head",
    "wendy": "wendy-link",
    "link": "wendy-link",
    "wendy-link": "wendy-link",
    "capability": "capability",
    "cap": "capability",
    "bootstrap": "bootstrap-capability",
    "any": "bootstrap-capability",
    "king": "bootstrap-capability",
    "bootstrap-capability": "bootstrap-capability",
    "godot": "godot-veneer",
    "veneer": "godot-veneer",
    "godot-veneer": "godot-veneer",
    "helen": "helen-alice",
    "alice": "helen-alice",
    "scene": "helen-alice",
    "helen-alice": "helen-alice",
    "space-time": "space-time",
    "spacetime": "space-time",
    "hqdm": "space-time",
    "extent": "space-time",
    "possibilia": "possibilia",
    "possibility": "possibilia",
    "quantale": "quantale",
    "combination": "quantale",
    "scoped-close": "scoped-close",
    "scope": "scoped-close",
    "closure": "scoped-close",
    "conflict": "recorded-conflict",
    "recorded-conflict": "recorded-conflict",
    "belnap": "recorded-conflict",
    "cheri": "cheri",
    "sel4": "sel4",
    "isolation": "sel4",
    "rina": "rina",
    "network": "rina",
    "session": "session",
    "login": "session",
    "lean": "lean4-kernel",
    "lean4": "lean4-kernel",
    "formal": "lean4-kernel",
    "lean4-kernel": "lean4-kernel",
}

_CACHE: dict[str, dict[str, Any]] = {}


def normalize_request(payload: dict[str, Any]) -> dict[str, Any]:
    role = str(payload.get("role") or "newcomer").strip().lower()
    if role not in VALID_ROLES:
        role = "newcomer"
    depth = str(payload.get("depth") or "brief").strip().lower()
    if depth not in VALID_DEPTHS:
        depth = "brief"
    raw_topics = payload.get("topics") or []
    if isinstance(raw_topics, str):
        raw_topics = [raw_topics]
    topics = sorted({str(topic).strip().lower() for topic in raw_topics if str(topic).strip()})
    question = re.sub(r"\s+", " ", str(payload.get("question") or "").strip())
    return {"role": role, "topics": topics, "depth": depth, "question": question}


def cache_key(payload: dict[str, Any]) -> str:
    normalized = normalize_request(payload)
    blob = json.dumps(normalized, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(blob.encode("utf-8")).hexdigest()


def load_graph() -> dict[str, Any]:
    if not GRAPH_PATH.is_file():
        from tools.build_graph import build_graph

        graph = build_graph()
        GRAPH_PATH.write_text(json.dumps(graph, indent=2) + "\n", encoding="utf-8")
        return graph
    return json.loads(GRAPH_PATH.read_text(encoding="utf-8"))


def _brick_matches_topic(brick: dict[str, Any], topic: str) -> bool:
    alias = TOPIC_ALIASES.get(topic, topic)
    haystacks = [
        brick["id"].lower(),
        brick["title"].lower(),
        brick["layer"].lower(),
        *[str(item).lower() for item in brick.get("audiences", [])],
    ]
    if alias == brick["id"]:
        return True
    return any(topic in field or alias in field for field in haystacks)


def select_seed_bricks(graph: dict[str, Any], role: str, topics: list[str]) -> list[str]:
    bricks = graph["bricks"]
    if topics:
        matched = [
            brick_id
            for brick_id, brick in bricks.items()
            if any(_brick_matches_topic(brick, topic) for topic in topics)
        ]
        if matched:
            return matched
    return [
        brick_id
        for brick_id, brick in bricks.items()
        if role in [str(item).lower() for item in brick.get("audiences", [])]
    ]


def transitive_prerequisites(graph: dict[str, Any], seeds: list[str]) -> list[str]:
    bricks = graph["bricks"]
    needed: set[str] = set()

    def walk(brick_id: str) -> None:
        if brick_id in needed:
            return
        needed.add(brick_id)
        for pred in bricks[brick_id]["prerequisites"]:
            walk(pred)

    for seed in seeds:
        if seed in bricks:
            walk(seed)
    order = [brick_id for brick_id in graph["order"] if brick_id in needed]
    return order


def load_brick_body(brick_id: str) -> str:
    path = BRICKS_DIR / f"{brick_id}.md"
    text = path.read_text(encoding="utf-8")
    if text.startswith("---"):
        parts = text.split("---", 2)
        if len(parts) == 3:
            return parts[2].strip()
    return text.strip()


def load_lens(role: str) -> str:
    path = LENSES_DIR / f"{role}.md"
    if not path.is_file():
        path = LENSES_DIR / "default.md"
    return path.read_text(encoding="utf-8").strip()


def _primer_and_tie_in(body: str) -> str:
    primer = ""
    tie = ""
    primer_match = re.search(r"> \*\*Concept Primer\.\*\*.*", body)
    if primer_match:
        primer = primer_match.group(0)
    tie_match = re.search(r"## Tie-in to Helen and Alice\n\n(.*)", body, re.S)
    if tie_match:
        tie = "## Tie-in to Helen and Alice\n\n" + tie_match.group(1).strip()
    title_match = re.search(r"^# .+$", body, re.M)
    title = title_match.group(0) if title_match else ""
    return "\n\n".join(part for part in (title, primer, tie) if part)


def stitch_offline(
    request: dict[str, Any],
    graph: dict[str, Any],
    brick_ids: list[str],
    lens: str,
) -> str:
    depth = request["depth"]
    lines = [
        "# Project Concrete December 26 briefing",
        "",
        f"**Role:** {request['role']}  ",
        f"**Depth:** {depth}  ",
        f"**Topics:** {', '.join(request['topics']) if request['topics'] else '(role default)'}  ",
        f"**Question:** {request['question'] or '(none)'}",
        "",
        "## How to read this briefing",
        "",
        lens,
        "",
        "## Concept path",
        "",
        "The graph walk selected these bricks, prerequisites first:",
        "",
    ]
    for brick_id in brick_ids:
        brick = graph["bricks"][brick_id]
        lines.append(f"- `{brick_id}` — {brick['title']}")
    lines.append("")

    for brick_id in brick_ids:
        brick = graph["bricks"][brick_id]
        body = load_brick_body(brick_id)
        lines.append(f"<!-- brick:{brick_id} -->")
        if depth == "brief":
            lines.append(_primer_and_tie_in(body))
        else:
            lines.append(body)
        if depth == "spec":
            lines.extend(
                [
                    "",
                    "### Specification notes",
                    "",
                    f"- Layer: `{brick['layer']}`",
                    f"- Prerequisites: {', '.join(f'`{p}`' for p in brick['prerequisites']) or '(none)'}",
                    f"- Conformance tiers: {', '.join(f'`{t}`' for t in brick['conformance_tiers'])}",
                    f"- Lean 4 modules: {', '.join(f'`{m}`' for m in brick['lean4_modules']) or '(none)'}",
                    f"- Example scene: `{brick['example_scene']}`",
                ]
            )
        lines.append("")

    lines.extend(
        [
            "## Answer sketch",
            "",
            _offline_answer(request, brick_ids),
            "",
            "_Generated in offline fallback mode: GEMINI_API_KEY was not set, so this briefing stitches the selected bricks and their prerequisite primers._",
        ]
    )
    return "\n".join(lines).strip() + "\n"


def _offline_answer(request: dict[str, Any], brick_ids: list[str]) -> str:
    question = request["question"] or "the selected topics"
    path = ", ".join(brick_ids) if brick_ids else "(no bricks)"
    return (
        f"For the question “{question}”, read the concept path in order: {path}. "
        "Use September spellings for DID, ContentHead, principal, and capability. "
        "Treat space-time, possibilia, Quantale, scoped close, and recorded conflict as CONCRETE ideas "
        "whose working names may still change. In Helen and Alice, Helen founds the circle, "
        "Alice authors under a capability check, and Godot reflects backend state only."
    )


def synthesize_with_gemini(
    request: dict[str, Any],
    graph: dict[str, Any],
    brick_ids: list[str],
    lens: str,
    offline_markdown: str,
) -> str:
    api_key = os.environ.get("GEMINI_API_KEY", "").strip()
    if not api_key:
        return offline_markdown

    from google import genai

    brick_packets = []
    for brick_id in brick_ids:
        brick = graph["bricks"][brick_id]
        brick_packets.append(
            f"## {brick['title']} (`{brick_id}`)\n\n{load_brick_body(brick_id)}"
        )
    prompt = "\n\n".join(
        [
            "You write briefings for Project Concrete December 26, a CONCRETE documentation test.",
            "Use only the supplied lens and bricks. Do not invent concepts.",
            "Keep September spellings: DID, ContentHead, principal, capability, Wendy-link, Circle of Trust, G.",
            "Conceptual working names may appear as in the bricks: space-time piece, possibilia, Quantale, scoped close, recorded conflict.",
            "Do not use the name FQ2S. Tie the answer to Helen and Alice.",
            f"Role: {request['role']}",
            f"Depth: {request['depth']}",
            f"Topics: {', '.join(request['topics'])}",
            f"Question: {request['question']}",
            "Lens:",
            lens,
            "Bricks in prerequisite order:",
            "\n\n".join(brick_packets),
            "Write a Markdown briefing. Start with a short answer to the question, then the concept path.",
        ]
    )
    client = genai.Client(api_key=api_key)
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
    )
    text = getattr(response, "text", None) or ""
    return text.strip() + "\n" if text.strip() else offline_markdown


def synthesize(payload: dict[str, Any], *, use_cache: bool = True) -> dict[str, Any]:
    request = normalize_request(payload)
    key = cache_key(request)
    if use_cache and key in _CACHE:
        cached = dict(_CACHE[key])
        cached["cached"] = True
        return cached

    graph = load_graph()
    seeds = select_seed_bricks(graph, request["role"], request["topics"])
    brick_ids = transitive_prerequisites(graph, seeds)
    lens = load_lens(request["role"])
    offline = stitch_offline(request, graph, brick_ids, lens)
    live = bool(os.environ.get("GEMINI_API_KEY", "").strip())
    markdown = synthesize_with_gemini(request, graph, brick_ids, lens, offline) if live else offline
    prerequisites = [
        brick_id
        for brick_id in brick_ids
        if brick_id not in seeds
    ]
    result = {
        "markdown": markdown,
        "role": request["role"],
        "depth": request["depth"],
        "topics": request["topics"],
        "question": request["question"],
        "bricks": brick_ids,
        "seeds": seeds,
        "prerequisites": prerequisites,
        "mode": "gemini" if live else "offline",
        "cached": False,
        "cache_key": key,
    }
    if use_cache:
        _CACHE[key] = dict(result)
    return result


def render_pdf(markdown_text: str) -> bytes:
    import markdown as markdown_lib
    from weasyprint import HTML

    body = markdown_lib.markdown(markdown_text, extensions=["extra", "sane_lists"])
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8"/>
  <title>Project Concrete December 26 briefing</title>
  <style>
    body {{ font-family: "Palatino Linotype", Palatino, "Book Antiqua", serif; margin: 2.2cm; color: #1b1b1b; line-height: 1.45; }}
    h1, h2, h3 {{ font-family: "Avenir Next", "Segoe UI", sans-serif; }}
    code {{ font-family: "IBM Plex Mono", "SFMono-Regular", monospace; font-size: 0.92em; }}
    blockquote {{ border-left: 3px solid #8a6a3b; margin-left: 0; padding-left: 1em; color: #333; }}
  </style>
</head>
<body>
{body}
</body>
</html>
"""
    return HTML(string=html, base_url=str(ROOT)).write_pdf()
