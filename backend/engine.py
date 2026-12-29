"""Ground a documentation prompt in the concept graph and generate Markdown."""

from __future__ import annotations

import hashlib
import json
import os
import re
from pathlib import Path
from typing import Any

from backend.retrieve import (
    CANDIDATE_LIMIT,
    EMBEDDING_DIMENSIONS,
    EMBEDDING_MODEL,
    EMBEDDINGS_PATH,
    MAX_SEEDS,
    candidate_catalogue,
    hybrid_scores,
    load_corpus,
    load_graph,
    primer_of,
    retrieve,
)

ROOT = Path(__file__).resolve().parents[1]
GRAPH_PATH = ROOT / "docs" / "concept_graph.json"
CONCEPT_NOTES_DIR = ROOT / "docs" / "concept-notes"
CHARTER_PATH = ROOT / "ARCHITECTURE_CHARTER.md"
EXAMPLES_DIR = ROOT / "docs" / "examples"
RUNNING_EXAMPLES_PATH = CONCEPT_NOTES_DIR / "running-examples.md"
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


def load_running_examples() -> str:
    parts: list[str] = []
    if RUNNING_EXAMPLES_PATH.is_file():
        parts.append(load_note_body("running-examples"))
    if EXAMPLES_DIR.is_dir():
        for path in sorted(EXAMPLES_DIR.glob("*.md")):
            parts.append(path.read_text(encoding="utf-8").strip())
    return "\n\n".join(part for part in parts if part)


def load_note_body(note_id: str) -> str:
    path = CONCEPT_NOTES_DIR / f"{note_id}.md"
    text = path.read_text(encoding="utf-8")
    if text.startswith("---"):
        parts = text.split("---", 2)
        if len(parts) == 3:
            return parts[2].strip()
    return text.strip()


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
    catalogue_text: str | None = None,
) -> str:
    packets = []
    for note_id in note_ids:
        note = graph["concept_notes"][note_id]
        packets.append(f"## {note['title']} (`{note_id}`)\n\n{load_note_body(note_id)}")
    charter = CHARTER_PATH.read_text(encoding="utf-8") if CHARTER_PATH.is_file() else ""
    example = load_running_examples()
    depth_rule = {
        "brief": "Write a short documentation piece: answer first, then only the ideas the reader needs.",
        "deep": "Write a full documentation piece with explanation, scene, and implications.",
        "spec": "Write a specification-flavoured piece: duties, names, prerequisites, and documented mechanisms.",
    }[request["depth"]]
    return "\n\n".join(
        [
            "You are the documentation generator for Project CONCRETE (December 26 Prototype).",
            "The programme is CONCRETE. This is not a separate standard and not FQ2S.",
            "You generate documentation for any prompt: explain, compare, draft a section, write an operator note, answer a design question, or produce a short spec.",
            "Ground every claim in the supplied charter, running examples, and ConceptNotes.",
            "If the prompt asks for something the corpus does not contain, say so plainly and do not invent architecture.",
            "If the prompt names an audience or manner of explanation, adapt the writing to that request. The ConceptNotes themselves stay the authority.",
            "Keep September spellings: DID, ContentHead, principal, Wendy-link, Circle of Trust, G, Helen, Alice. Use authority for the grant one user gives another, capability for the seL4 token, and bootstrap authority for the special first grant.",
            "Conceptual working names may be used as in the ConceptNotes: space-time piece, possibilia, Quantale, scoped close, recorded conflict. Say when a spelling is provisional.",
            "Tie operational claims to the running examples that show the concept. A note may use more than one example. Helen and Alice is one of those examples.",
            "The prompt may use ordinary wording rather than ConceptNote titles. Map it onto the supplied notes.",
            "Bring related ConceptNotes together when the answer depends on them, including co-dependencies the prompt did not name.",
            depth_rule,
            "Write Markdown. Start with a direct answer or draft that satisfies the prompt. Then give the supporting documentation. End with a short Sources list of ConceptNote ids.",
            f"Depth: {request['depth']}",
            f"Topic hints: {', '.join(request['topics']) or '(none)'}",
            "Prompt:",
            request["prompt"] or "(empty prompt — write a short orientation to this corpus)",
            "Charter:",
            charter,
            "Running examples:",
            example,
            "Candidate ConceptNotes from hybrid retrieval:",
            catalogue_text or catalogue(graph),
            "Selected ConceptNotes in prerequisite order:",
            "\n\n".join(packets),
        ]
    )


def gemini_client():
    api_key = gemini_key()
    if not api_key:
        return None

    from google import genai
    from google.genai import types

    return genai.Client(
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


def parse_note_ids(text: str, graph: dict[str, Any]) -> list[str]:
    blob = text.strip()
    if blob.startswith("```"):
        blob = re.sub(r"^```(?:json)?\s*", "", blob)
        blob = re.sub(r"\s*```$", "", blob)
    try:
        parsed = json.loads(blob)
    except json.JSONDecodeError:
        match = re.search(r"\[.*\]", blob, flags=re.S)
        if not match:
            return []
        try:
            parsed = json.loads(match.group(0))
        except json.JSONDecodeError:
            return []
    if not isinstance(parsed, list):
        return []
    found: list[str] = []
    for item in parsed:
        note_id = str(item).strip()
        if note_id in graph["concept_notes"] and note_id not in found:
            found.append(note_id)
    return found[:MAX_SEEDS]


def _embedding_values(result: Any) -> list[float]:
    embeddings = getattr(result, "embeddings", None) or []
    if embeddings:
        values = getattr(embeddings[0], "values", None)
        if values:
            return [float(value) for value in values]
    embedding = getattr(result, "embedding", None)
    values = getattr(embedding, "values", None) if embedding is not None else None
    return [float(value) for value in values] if values else []


def embed_texts(texts: list[str]) -> list[list[float]]:
    client = gemini_client()
    if client is None:
        return []
    vectors: list[list[float]] = []
    for text in texts:
        result = client.models.embed_content(
            model=EMBEDDING_MODEL,
            contents=text,
            config={"output_dimensionality": EMBEDDING_DIMENSIONS},
        )
        values = _embedding_values(result)
        if len(values) != EMBEDDING_DIMENSIONS:
            raise RuntimeError("embedding dimension mismatch")
        vectors.append(values)
    return vectors


def embed_query(prompt: str) -> list[float] | None:
    if not prompt or not EMBEDDINGS_PATH.is_file():
        return None
    vectors = embed_texts([prompt])
    return vectors[0] if vectors else None


def gemini_seed_notes(prompt: str, catalogue_text: str, graph: dict[str, Any]) -> list[str]:
    client = gemini_client()
    if client is None or not prompt:
        return []
    request = "\n\n".join(
        [
            "Select the ConceptNote ids needed to answer this documentation question.",
            "The question may use ordinary wording rather than the note titles.",
            "Include notes the question implies, and notes needed because of co-dependencies.",
            "Return only a JSON array of ids from the candidate list.",
            f"Question: {prompt}",
            "Candidates:",
            catalogue_text,
        ]
    )
    response = client.models.generate_content(model=GEMINI_MODEL, contents=request)
    text = getattr(response, "text", None) or ""
    return parse_note_ids(text, graph)


def synthesize_with_gemini(
    request: dict[str, Any],
    graph: dict[str, Any],
    note_ids: list[str],
    offline_markdown: str,
    catalogue_text: str,
) -> str:
    client = gemini_client()
    if client is None:
        return offline_markdown
    response = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=documentation_prompt(request, graph, note_ids, catalogue_text),
    )
    text = getattr(response, "text", None) or ""
    return text.strip() + "\n" if text.strip() else offline_markdown


def retrieve_for_request(request: dict[str, Any], *, live: bool) -> dict[str, Any]:
    corpus = load_corpus()
    query_vector = None
    extra_seeds: list[str] = []
    if live:
        try:
            query_vector = embed_query(request["prompt"])
        except Exception as exc:
            print(f"query embedding unavailable: {type(exc).__name__}: {str(exc)[:200]}")
        preview = retrieve(
            request["prompt"],
            request["topics"],
            corpus=corpus,
            query_vector=query_vector,
        )
        if preview["seeds"] in (["concrete", "helen-alice"], ["concrete", "documentation", "helen-alice"]):
            try:
                scores = hybrid_scores(corpus, request["prompt"], query_vector=query_vector)
                extra_seeds = gemini_seed_notes(
                    request["prompt"],
                    candidate_catalogue(corpus, scores, CANDIDATE_LIMIT),
                    corpus.graph,
                )
            except Exception as exc:
                print(f"gemini seed selection unavailable: {type(exc).__name__}: {str(exc)[:200]}")
    return retrieve(
        request["prompt"],
        request["topics"],
        corpus=corpus,
        query_vector=query_vector,
        extra_seeds=extra_seeds,
    )


def synthesize(payload: dict[str, Any], *, use_cache: bool = True) -> dict[str, Any]:
    request = normalize_request(payload)
    key = cache_key(request)
    if use_cache and key in _CACHE:
        cached = dict(_CACHE[key])
        cached["cached"] = True
        return cached

    live = bool(gemini_key())
    retrieval = retrieve_for_request(request, live=live)
    graph = load_graph()
    seeds = retrieval["seeds"]
    note_ids = retrieval["concept_notes"]
    corpus = load_corpus()
    catalogue_text = candidate_catalogue(
        corpus,
        {note_id: retrieval["scores"].get(note_id, 0.0) for note_id in retrieval["candidates"]},
        CANDIDATE_LIMIT,
    )
    offline = stitch_offline(request, graph, note_ids)
    mode = "gemini" if live else "offline"
    markdown = offline
    if live:
        try:
            markdown = synthesize_with_gemini(request, graph, note_ids, offline, catalogue_text)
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
        "retrieval_mode": retrieval["mode"],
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
