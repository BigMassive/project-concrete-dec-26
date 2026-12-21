"""Ground a documentation prompt in the concept graph and generate Markdown."""

from __future__ import annotations

import hashlib
import json
import os
import re
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
GRAPH_PATH = ROOT / "docs" / "concept_graph.json"
CONCEPT_NOTES_DIR = ROOT / "docs" / "concept-notes"
CHARTER_PATH = ROOT / "ARCHITECTURE_CHARTER.md"
EXAMPLE_PATH = ROOT / "RUNNING_EXAMPLE.md"
DOCUMENTATION_PATH = CONCEPT_NOTES_DIR / "documentation.md"
DEFAULT_SECRETS_FILE = Path.home() / ".config" / "concrete-dec-26" / "secrets.env"

VALID_DEPTHS = ("brief", "deep", "spec")
GEMINI_MODEL = "gemini-3.8-flash"
GEMINI_TIMEOUT_MS = 40_000
OFFLINE_FOOTER = (
    "_Offline mode: no GEMINI_API_KEY is available outside the repository, "
    "so this draft is assembled from the concept graph rather than written by the model._"
)
FALLBACK_FOOTER = (
    "_The live model was busy or did not answer in time, so this draft is assembled "
    "from the concept graph. Try again later for a written answer._"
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
    "dids": "did",
    "principal": "principal",
    "pubkey": "principal",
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
    "wendy-link": "wendy-link",
    "capability": "capability",
    "capabilities": "capability",
    "cap": "capability",
    "bootstrap": "bootstrap-capability",
    "king": "bootstrap-capability",
    "bootstrap-capability": "bootstrap-capability",
    "godot": "godot-veneer",
    "veneer": "godot-veneer",
    "console": "godot-veneer",
    "godot-veneer": "godot-veneer",
    "helen": "helen-alice",
    "alice": "helen-alice",
    "helen-alice": "helen-alice",
    "space-time": "space-time",
    "spacetime": "space-time",
    "hqdm": "space-time",
    "possibilia": "possibilia",
    "quantale": "quantale",
    "scoped-close": "scoped-close",
    "scope": "scoped-close",
    "conflict": "recorded-conflict",
    "recorded-conflict": "recorded-conflict",
    "cheri": "cheri",
    "sel4": "sel4",
    "rina": "rina",
    "session": "session",
    "login": "session",
    "lean": "lean4-kernel",
    "lean4": "lean4-kernel",
    "lean4-kernel": "lean4-kernel",
    "documentation": "documentation",
    "docs": "documentation",
    "corpus": "documentation",
    "conceptnote": "documentation",
    "concept-note": "documentation",
    "concept-notes": "documentation",
}

_CACHE: dict[str, dict[str, Any]] = {}


def _is_inside_repo(path: Path) -> bool:
    resolved = path.resolve()
    home_config = (Path.home() / ".config").resolve()
    try:
        resolved.relative_to(home_config)
        return False
    except ValueError:
        pass
    try:
        resolved.relative_to(ROOT.resolve())
        return True
    except ValueError:
        return False


def secrets_file() -> Path | None:
    explicit = os.environ.get("CONCRETE_SECRETS_FILE", "").strip()
    path = Path(explicit).expanduser() if explicit else DEFAULT_SECRETS_FILE
    if _is_inside_repo(path):
        raise RuntimeError(
            "Secret keys must stay outside the repository. "
            "Move the secrets file out of the tree, for example to "
            f"{DEFAULT_SECRETS_FILE}."
        )
    return path if path.is_file() else None


def load_external_secrets() -> None:
    path = secrets_file()
    if path is None:
        return
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


def gemini_key() -> str:
    load_external_secrets()
    return (os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY") or "").strip()


def normalize_request(payload: dict[str, Any]) -> dict[str, Any]:
    depth = str(payload.get("depth") or "brief").strip().lower()
    if depth not in VALID_DEPTHS:
        depth = "brief"
    raw_topics = payload.get("topics") or []
    if isinstance(raw_topics, str):
        raw_topics = [raw_topics]
    topics = sorted({str(topic).strip().lower() for topic in raw_topics if str(topic).strip()})
    prompt = str(payload.get("prompt") or payload.get("question") or "").strip()
    prompt = re.sub(r"[ \t]+", " ", prompt)
    return {"topics": topics, "depth": depth, "prompt": prompt, "question": prompt}


def cache_key(payload: dict[str, Any]) -> str:
    normalized = normalize_request(payload)
    blob = json.dumps(
        {
            "topics": normalized["topics"],
            "depth": normalized["depth"],
            "prompt": normalized["prompt"],
        },
        sort_keys=True,
        separators=(",", ":"),
    )
    return hashlib.sha256(blob.encode("utf-8")).hexdigest()


def load_graph() -> dict[str, Any]:
    if not GRAPH_PATH.is_file():
        from tools.build_graph import build_graph

        graph = build_graph()
        GRAPH_PATH.write_text(json.dumps(graph, indent=2) + "\n", encoding="utf-8")
        return graph
    return json.loads(GRAPH_PATH.read_text(encoding="utf-8"))


def _note_matches_topic(note: dict[str, Any], topic: str) -> bool:
    alias = TOPIC_ALIASES.get(topic, topic)
    if alias == note["id"]:
        return True
    haystacks = [
        note["id"].lower(),
        note["title"].lower(),
        note["layer"].lower(),
    ]
    return any(topic == field or alias == field for field in haystacks)


def seeds_from_prompt(graph: dict[str, Any], prompt: str) -> list[str]:
    text = prompt.lower()
    tokens = set(re.findall(r"[a-z0-9][a-z0-9:-]*", text))
    matched: list[str] = []
    for note_id, note in graph["concept_notes"].items():
        title = note["title"].lower()
        if note_id in text or title in text:
            matched.append(note_id)
            continue
        for token in tokens:
            alias = TOPIC_ALIASES.get(token)
            if alias == note_id:
                matched.append(note_id)
                break
    return matched


def select_seed_notes(graph: dict[str, Any], topics: list[str], prompt: str) -> list[str]:
    notes = graph["concept_notes"]
    matched: list[str] = []
    for topic in topics:
        for note_id, note in notes.items():
            if _note_matches_topic(note, topic) and note_id not in matched:
                matched.append(note_id)
    for note_id in seeds_from_prompt(graph, prompt):
        if note_id not in matched:
            matched.append(note_id)
    if matched:
        return matched
    if prompt:
        return ["concrete", "helen-alice"]
    return ["concrete", "documentation", "helen-alice"]


def transitive_prerequisites(graph: dict[str, Any], seeds: list[str]) -> list[str]:
    notes = graph["concept_notes"]
    needed: set[str] = set()

    def walk(note_id: str) -> None:
        if note_id in needed or note_id not in notes:
            return
        needed.add(note_id)
        for pred in notes[note_id]["prerequisites"]:
            walk(pred)

    for seed in seeds:
        walk(seed)
    return [note_id for note_id in graph["order"] if note_id in needed]


def load_note_body(note_id: str) -> str:
    path = CONCEPT_NOTES_DIR / f"{note_id}.md"
    text = path.read_text(encoding="utf-8")
    if text.startswith("---"):
        parts = text.split("---", 2)
        if len(parts) == 3:
            return parts[2].strip()
    return text.strip()


def primer_of(body: str) -> str:
    match = re.search(r"> \*\*Concept Primer\.\*\*\s*(.*)", body)
    return match.group(1).strip() if match else ""


def catalogue(graph: dict[str, Any]) -> str:
    lines = []
    for note_id in graph["order"]:
        note = graph["concept_notes"][note_id]
        primer = primer_of(load_note_body(note_id))
        lines.append(f"- `{note_id}` — {note['title']}: {primer}")
    return "\n".join(lines)


def stitch_offline(
    request: dict[str, Any],
    graph: dict[str, Any],
    note_ids: list[str],
    *,
    footer: str | None = None,
) -> str:
    prompt = request["prompt"] or "(no prompt)"
    lines = [
        "# Documentation draft",
        "",
        f"**Prompt:** {prompt}  ",
        f"**Depth:** {request['depth']}",
        "",
        "## Direct response",
        "",
        _offline_answer(request, graph, note_ids),
        "",
        "## Grounding path",
        "",
    ]
    for note_id in note_ids:
        note = graph["concept_notes"][note_id]
        lines.append(f"- `{note_id}` — {note['title']}")
    lines.append("")
    for note_id in note_ids:
        body = load_note_body(note_id)
        primer = primer_of(body)
        title = graph["concept_notes"][note_id]["title"]
        lines.append(f"### {title}")
        lines.append("")
        if primer:
            lines.append(primer)
            lines.append("")
        if request["depth"] != "brief":
            lines.append(body)
            lines.append("")
    lines.append(footer or OFFLINE_FOOTER)
    return "\n".join(lines).strip() + "\n"


def _offline_answer(request: dict[str, Any], graph: dict[str, Any], note_ids: list[str]) -> str:
    prompt = request["prompt"] or "this documentation request"
    bits = []
    for note_id in note_ids:
        primer = primer_of(load_note_body(note_id))
        if primer:
            bits.append(f"**{graph['concept_notes'][note_id]['title']}.** {primer}")
        if request["depth"] == "brief" and len(bits) >= 4:
            break
    joined = " ".join(bits) if bits else "The graph has no matching ConceptNote for this prompt."
    return (
        f"The prompt was: {prompt} "
        f"This draft is not written by the model. The grounded reply is the relevant primers, in order. {joined}"
    )


def documentation_prompt(
    request: dict[str, Any],
    graph: dict[str, Any],
    note_ids: list[str],
) -> str:
    packets = []
    for note_id in note_ids:
        note = graph["concept_notes"][note_id]
        packets.append(f"## {note['title']} (`{note_id}`)\n\n{load_note_body(note_id)}")
    charter = CHARTER_PATH.read_text(encoding="utf-8") if CHARTER_PATH.is_file() else ""
    example = EXAMPLE_PATH.read_text(encoding="utf-8") if EXAMPLE_PATH.is_file() else ""
    depth_rule = {
        "brief": "Write a short documentation piece: answer first, then only the ideas the reader needs.",
        "deep": "Write a full documentation piece with explanation, scene, and implications.",
        "spec": "Write a specification-flavoured piece: duties, names, prerequisites, and what is still paper.",
    }[request["depth"]]
    return "\n\n".join(
        [
            "You are the documentation generator for Project CONCRETE (December 26 Prototype).",
            "The programme is CONCRETE. This is not a separate standard and not FQ2S.",
            "You generate documentation for any prompt: explain, compare, draft a section, write an operator note, answer a design question, or produce a short spec.",
            "Ground every claim in the supplied charter, running example, and ConceptNotes.",
            "If the prompt asks for something the corpus does not contain, say so plainly and do not invent architecture.",
            "If the prompt names an audience or manner of explanation, adapt the writing to that request. The ConceptNotes themselves stay the authority.",
            "Keep September spellings: DID, ContentHead, principal, capability, Wendy-link, Circle of Trust, G, bootstrap capability, Helen, Alice.",
            "Conceptual working names may be used as in the ConceptNotes: space-time piece, possibilia, Quantale, scoped close, recorded conflict. Say when a spelling is provisional.",
            "Tie operational claims to Helen and Alice when that helps.",
            depth_rule,
            "Write Markdown. Start with a direct answer or draft that satisfies the prompt. Then give the supporting documentation. End with a short Sources list of ConceptNote ids.",
            f"Depth: {request['depth']}",
            f"Topic hints: {', '.join(request['topics']) or '(none)'}",
            "Prompt:",
            request["prompt"] or "(empty prompt — write a short orientation to this corpus)",
            "Charter:",
            charter,
            "Running example:",
            example,
            "Catalogue of all ConceptNotes:",
            catalogue(graph),
            "Selected ConceptNotes in prerequisite order:",
            "\n\n".join(packets),
        ]
    )


def synthesize_with_gemini(
    request: dict[str, Any],
    graph: dict[str, Any],
    note_ids: list[str],
    offline_markdown: str,
) -> str:
    api_key = gemini_key()
    if not api_key:
        return offline_markdown

    from google import genai
    from google.genai import types

    client = genai.Client(
        api_key=api_key,
        http_options=types.HttpOptions(
            timeout=GEMINI_TIMEOUT_MS,
            retry_options=types.HttpRetryOptions(
                attempts=2,
                initial_delay=1.0,
                max_delay=4.0,
                http_status_codes=[429, 503],
            ),
        ),
    )
    response = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=documentation_prompt(request, graph, note_ids),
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
    seeds = select_seed_notes(graph, request["topics"], request["prompt"])
    note_ids = transitive_prerequisites(graph, seeds)
    offline = stitch_offline(request, graph, note_ids)
    live = bool(gemini_key())
    mode = "gemini" if live else "offline"
    markdown = offline
    if live:
        try:
            markdown = synthesize_with_gemini(request, graph, note_ids, offline)
        except Exception as exc:
            print(f"gemini unavailable, serving offline draft: {type(exc).__name__}: {str(exc)[:200]}")
            markdown = stitch_offline(request, graph, note_ids, footer=FALLBACK_FOOTER)
            mode = "offline-fallback"
    prerequisites = [note_id for note_id in note_ids if note_id not in seeds]
    result = {
        "markdown": markdown,
        "depth": request["depth"],
        "topics": request["topics"],
        "prompt": request["prompt"],
        "question": request["prompt"],
        "concept_notes": note_ids,
        "seeds": seeds,
        "prerequisites": prerequisites,
        "mode": mode,
        "cached": False,
        "cache_key": key,
    }
    if use_cache and mode != "offline-fallback":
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
  <title>Project CONCRETE (December 26 Prototype) documentation</title>
  <style>
    body {{ font-family: "Avenir Next", "Segoe UI", "Nimbus Sans", "DejaVu Sans", sans-serif; margin: 2.2cm; color: #1b1b1b; line-height: 1.5; }}
    h1, h2, h3 {{ font-family: "Avenir Next", "Segoe UI", "Nimbus Sans", "DejaVu Sans", sans-serif; }}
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
