"""Graph-native ConceptNote retrieval: hybrid seeds, then a bounded graph walk."""

from __future__ import annotations

import json
import math
import re
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
GRAPH_PATH = ROOT / "docs" / "concept_graph.json"
CONCEPT_NOTES_DIR = ROOT / "docs" / "concept-notes"
OVERVIEWS_DIR = ROOT / "docs" / "overviews"
INDEX_PATH = ROOT / "docs" / "concept_index.json"
EMBEDDINGS_PATH = ROOT / "docs" / "concept_embeddings.json"

EMBEDDING_MODEL = "gemini-embedding-001"
EMBEDDING_DIMENSIONS = 768
MAX_SEEDS = 8
MAX_WALK_SEEDS = 12
MAX_SELECTED = 16
MAX_USED_BY = 4
MAX_WALK_ROUNDS = 3
CANDIDATE_LIMIT = 32
BM25_K1 = 1.5
BM25_B = 0.75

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
    "name": "did",
    "names": "did",
    "principal": "principal",
    "pubkey": "principal",
    "circle": "circle-of-trust",
    "cot": "circle-of-trust",
    "circle-of-trust": "circle-of-trust",
    "info": "info-object",
    "information": "info-object",
    "info-object": "info-object",
    "document": "info-object",
    "data": "data-object",
    "data-object": "data-object",
    "contenthead": "content-head",
    "head": "content-head",
    "content-head": "content-head",
    "wendy": "wendy-link",
    "wendy-link": "wendy-link",
    "authority": "authority",
    "authorities": "authority",
    "capability": "capability",
    "capabilities": "capability",
    "cap": "capability",
    "allowed": "authority",
    "permission": "authority",
    "grant": "authority",
    "granted": "authority",
    "refuse": "authority",
    "refused": "authority",
    "bootstrap": "bootstrap-authority",
    "king": "bootstrap-authority",
    "bootstrap-authority": "bootstrap-authority",
    "bootstrap-capability": "bootstrap-authority",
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

ACTION_ALIASES = {
    "change": ("content-head", "authority"),
    "changed": ("content-head", "authority"),
    "alter": ("content-head", "authority"),
    "update": ("content-head", "did"),
    "updated": ("content-head", "did"),
    "advance": ("content-head", "authority"),
    "mutate": ("content-head", "authority"),
    "edit": ("content-head", "info-object"),
    "write": ("authority", "content-head"),
    "wrote": ("content-head", "info-object"),
    "written": ("content-head", "info-object"),
    "read": ("authority", "info-object"),
}

LAYER_ALIASES = {
    "programme": "programme",
    "program": "programme",
    "names": "names",
    "people": "names",
    "objects": "objects",
    "object": "objects",
    "authority": "authority",
    "conceptual": "conceptual",
    "scene": "scene",
    "node-track": "node-track",
    "later": "node-track",
    "paper": "node-track",
}

OVERVIEW_LAYERS = {
    "programme": ("programme",),
    "names-and-objects": ("names", "objects"),
    "authority": ("authority",),
    "scene": ("scene",),
    "conceptual": ("conceptual",),
    "node-track": ("node-track",),
    "later-paper": ("node-track",),
}

_PHRASE_RE: dict[str, re.Pattern[str]] = {}

STOPWORDS = {
    "a", "an", "and", "are", "as", "at", "be", "but", "by", "can", "do", "does",
    "for", "from", "how", "if", "in", "into", "is", "it", "its", "of", "on",
    "or", "should", "that", "the", "their", "them", "then", "this", "to", "was",
    "what", "when", "where", "which", "who", "why", "with", "would", "you",
    "your", "about", "after", "before", "please", "explain", "say", "tell",
    "give", "show", "include", "including", "need", "needs", "use", "using",
}

WEAK_BODY_ALIASES = {
    "helen", "alice", "head", "data", "info", "information", "ground", "truth",
    "lab", "docs", "corpus", "scope", "console", "king", "cap", "circle",
    "programme", "documentation", "login",
}
BODY_SCAN_SKIP = {"concrete", "documentation", "authority"}

_CORPUS: Corpus | None = None


def strip_frontmatter(text: str) -> str:
    if text.startswith("---"):
        parts = text.split("---", 2)
        if len(parts) == 3:
            return parts[2].strip()
    return text.strip()


def primer_of(body: str) -> str:
    match = re.search(r"> \*\*Concept Primer\.\*\*\s*(.*)", body)
    return match.group(1).strip() if match else ""


def tokenize(text: str) -> list[str]:
    tokens = re.findall(r"[a-z0-9][a-z0-9:-]*", text.lower())
    return [token for token in tokens if token not in STOPWORDS and len(token) > 2]


def mentions_phrase(text: str, phrase: str) -> bool:
    phrase = phrase.strip().lower()
    if not phrase:
        return False
    pattern = _PHRASE_RE.get(phrase)
    if pattern is None:
        pattern = re.compile(rf"(?<![a-z0-9]){re.escape(phrase)}(?![a-z0-9])")
        _PHRASE_RE[phrase] = pattern
    return pattern.search(text.lower()) is not None


def mentions_exact(text: str, phrase: str) -> bool:
    phrase = phrase.strip()
    if not phrase:
        return False
    key = f"exact:{phrase}"
    pattern = _PHRASE_RE.get(key)
    if pattern is None:
        pattern = re.compile(rf"(?<![A-Za-z0-9]){re.escape(phrase)}(?![A-Za-z0-9])")
        _PHRASE_RE[key] = pattern
    return pattern.search(text) is not None


def mentions_token(text: str, token: str) -> bool:
    if mentions_phrase(text, token):
        return True
    if len(token) < 5:
        return False
    return re.search(rf"(?<![a-z0-9]){re.escape(token)}[a-z0-9]*", text.lower()) is not None


def cosine(left: list[float], right: list[float]) -> float:
    if not left or not right or len(left) != len(right):
        return 0.0
    dot = 0.0
    left_norm = 0.0
    right_norm = 0.0
    for a, b in zip(left, right):
        dot += a * b
        left_norm += a * a
        right_norm += b * b
    if left_norm <= 0.0 or right_norm <= 0.0:
        return 0.0
    return dot / math.sqrt(left_norm * right_norm)


@dataclass
class Corpus:
    graph: dict[str, Any]
    bodies: dict[str, str]
    overviews: dict[str, str]
    embeddings: dict[str, list[float]] = field(default_factory=dict)
    embedding_model: str = ""
    primers: dict[str, str] = field(default_factory=dict)
    lowered_bodies: dict[str, str] = field(default_factory=dict)
    used_by_map: dict[str, list[str]] = field(default_factory=dict)
    title_phrases: list[tuple[str, str]] = field(default_factory=list)
    doc_tokens: dict[str, list[str]] = field(default_factory=dict)
    doc_tf: dict[str, Counter[str]] = field(default_factory=dict)
    doc_len: dict[str, int] = field(default_factory=dict)
    df: Counter[str] = field(default_factory=Counter)
    avgdl: float = 0.0

    def note(self, note_id: str) -> dict[str, Any]:
        return self.graph["concept_notes"][note_id]

    def body(self, note_id: str) -> str:
        return self.bodies.get(note_id, "")


def load_graph() -> dict[str, Any]:
    if not GRAPH_PATH.is_file():
        from tools.build_graph import build_graph

        graph = build_graph()
        GRAPH_PATH.write_text(json.dumps(graph, indent=2) + "\n", encoding="utf-8")
        return graph
    return json.loads(GRAPH_PATH.read_text(encoding="utf-8"))


def load_note_bodies(graph: dict[str, Any]) -> dict[str, str]:
    bodies: dict[str, str] = {}
    for note_id in graph["concept_notes"]:
        path = CONCEPT_NOTES_DIR / f"{note_id}.md"
        bodies[note_id] = strip_frontmatter(path.read_text(encoding="utf-8")) if path.is_file() else ""
    return bodies


def load_overviews() -> dict[str, str]:
    overviews: dict[str, str] = {}
    if not OVERVIEWS_DIR.is_dir():
        return overviews
    for path in sorted(OVERVIEWS_DIR.glob("*.md")):
        overviews[path.stem] = path.read_text(encoding="utf-8")
    return overviews


def load_embeddings() -> tuple[str, dict[str, list[float]]]:
    if not EMBEDDINGS_PATH.is_file():
        return "", {}
    payload = json.loads(EMBEDDINGS_PATH.read_text(encoding="utf-8"))
    vectors = payload.get("vectors") or {}
    cleaned = {
        note_id: [float(value) for value in vector]
        for note_id, vector in vectors.items()
        if isinstance(vector, list)
    }
    return str(payload.get("model") or ""), cleaned


def build_bm25_fields(corpus: Corpus) -> None:
    corpus.doc_tokens = {}
    corpus.doc_tf = {}
    corpus.doc_len = {}
    corpus.primers = {}
    corpus.lowered_bodies = {}
    corpus.df = Counter()
    total_len = 0
    for note_id, note in corpus.graph["concept_notes"].items():
        body = corpus.body(note_id)
        primer = primer_of(body)
        corpus.primers[note_id] = primer.lower()
        corpus.lowered_bodies[note_id] = body.lower()
        text = " ".join(
            [
                note_id.replace("-", " "),
                note["title"],
                note["layer"],
                primer,
                body,
            ]
        )
        tokens = tokenize(text)
        tf = Counter(tokens)
        corpus.doc_tokens[note_id] = tokens
        corpus.doc_tf[note_id] = tf
        corpus.doc_len[note_id] = len(tokens)
        total_len += len(tokens)
        for token in tf:
            corpus.df[token] += 1
    count = max(len(corpus.doc_len), 1)
    corpus.avgdl = total_len / count
    corpus.used_by_map = {note_id: [] for note_id in corpus.graph["concept_notes"]}
    for note_id, note in corpus.graph["concept_notes"].items():
        for pred in note["prerequisites"]:
            if pred in corpus.used_by_map:
                corpus.used_by_map[pred].append(note_id)
    for note_id, children in corpus.used_by_map.items():
        corpus.used_by_map[note_id] = [child for child in corpus.graph["order"] if child in children]
    corpus.title_phrases = []
    for note_id, note in corpus.graph["concept_notes"].items():
        if note_id in BODY_SCAN_SKIP:
            continue
        corpus.title_phrases.append((note_id, note_id))
        title = note["title"]
        if title != note_id:
            corpus.title_phrases.append((title, note_id))


def make_corpus(
    graph: dict[str, Any] | None = None,
    bodies: dict[str, str] | None = None,
    overviews: dict[str, str] | None = None,
    embeddings: dict[str, list[float]] | None = None,
    embedding_model: str = "",
) -> Corpus:
    graph = graph if graph is not None else load_graph()
    corpus = Corpus(
        graph=graph,
        bodies=bodies if bodies is not None else load_note_bodies(graph),
        overviews=overviews if overviews is not None else load_overviews(),
        embeddings=embeddings if embeddings is not None else {},
        embedding_model=embedding_model,
    )
    if embeddings is None:
        model, vectors = load_embeddings()
        corpus.embeddings = vectors
        corpus.embedding_model = model
    build_bm25_fields(corpus)
    return corpus


def load_corpus(*, refresh: bool = False) -> Corpus:
    global _CORPUS
    from backend.sync import ensure_corpus_current

    changed = ensure_corpus_current()
    if _CORPUS is None or refresh or changed:
        _CORPUS = make_corpus()
    return _CORPUS


def bm25_score(corpus: Corpus, query_tokens: list[str], note_id: str) -> float:
    if not query_tokens or note_id not in corpus.doc_tf:
        return 0.0
    score = 0.0
    tf = corpus.doc_tf[note_id]
    doc_len = corpus.doc_len[note_id] or 1
    n_docs = max(len(corpus.doc_tf), 1)
    avgdl = corpus.avgdl or 1.0
    for token in query_tokens:
        freq = tf.get(token, 0)
        if not freq:
            continue
        df = corpus.df.get(token, 0)
        idf = math.log(1.0 + (n_docs - df + 0.5) / (df + 0.5))
        denom = freq + BM25_K1 * (1.0 - BM25_B + BM25_B * doc_len / avgdl)
        score += idf * (freq * (BM25_K1 + 1.0) / denom)
    return score


def notes_named_in_text(corpus: Corpus, text: str) -> list[str]:
    tokens = set(re.findall(r"[A-Za-z0-9][A-Za-z0-9:-]*", text))
    lowered_tokens = {token.lower() for token in tokens}
    matched: list[str] = []
    for phrase, note_id in corpus.title_phrases:
        if note_id in matched:
            continue
        first = re.findall(r"[A-Za-z0-9][A-Za-z0-9:-]*", phrase)
        if first and first[0] not in tokens and first[0].lower() not in lowered_tokens:
            continue
        if mentions_exact(text, phrase):
            matched.append(note_id)
    for token in lowered_tokens:
        if token in WEAK_BODY_ALIASES or len(token) < 5:
            continue
        alias = TOPIC_ALIASES.get(token)
        if alias and alias not in BODY_SCAN_SKIP and alias not in matched:
            matched.append(alias)
    return matched


def used_by(graph: dict[str, Any], note_id: str) -> list[str]:
    found: list[str] = []
    for other_id, note in graph["concept_notes"].items():
        if note_id in note["prerequisites"]:
            found.append(other_id)
    return [other_id for other_id in graph["order"] if other_id in found]


def append_unique(target: list[str], note_ids: list[str], graph: dict[str, Any]) -> None:
    for note_id in note_ids:
        if note_id in graph["concept_notes"] and note_id not in target:
            target.append(note_id)


def decompose_question(prompt: str) -> dict[str, Any]:
    text = prompt.lower()
    tokens = tokenize(prompt)
    raw_tokens = set(re.findall(r"[a-z0-9][a-z0-9:-]*", text))
    alias_hits: list[str] = []
    action_hits: list[str] = []
    layer_hits: list[str] = []
    for token in raw_tokens:
        alias = TOPIC_ALIASES.get(token)
        if alias and alias not in alias_hits:
            alias_hits.append(alias)
        for note_id in ACTION_ALIASES.get(token, ()):
            if note_id not in action_hits:
                action_hits.append(note_id)
        layer = LAYER_ALIASES.get(token)
        if layer and layer not in layer_hits:
            layer_hits.append(layer)
    return {
        "tokens": tokens,
        "alias_hits": alias_hits,
        "action_hits": action_hits,
        "layer_hits": layer_hits,
    }


def overview_boosts(corpus: Corpus, prompt: str, query_tokens: list[str]) -> dict[str, float]:
    boosts: dict[str, float] = defaultdict(float)
    for name, text in corpus.overviews.items():
        score = 0.0
        lowered = text.lower()
        for token in query_tokens:
            if mentions_token(lowered, token):
                score += 1.0
        if mentions_phrase(prompt, name.replace("-", " ")) or mentions_phrase(prompt, name):
            score += 3.0
        if score < 2.0:
            continue
        for linked in re.findall(r"concept-notes/([a-z0-9-]+)\.md", text):
            boosts[linked] += 1.6
    return boosts


def hybrid_scores(
    corpus: Corpus,
    prompt: str,
    *,
    query_vector: list[float] | None = None,
) -> dict[str, float]:
    decomposition = decompose_question(prompt)
    query_tokens = decomposition["tokens"]
    text = prompt.lower()
    overview = overview_boosts(corpus, prompt, query_tokens)
    bm25_raw = {note_id: bm25_score(corpus, query_tokens, note_id) for note_id in corpus.graph["concept_notes"]}
    max_bm25 = max(bm25_raw.values(), default=0.0) or 1.0
    scores: dict[str, float] = {}
    for note_id, note in corpus.graph["concept_notes"].items():
        primer = corpus.primers.get(note_id, "")
        title = note["title"].lower()
        score = 0.0
        if mentions_phrase(text, note_id) or mentions_phrase(text, title):
            score += 8.0
        title_tokens = set(re.findall(r"[a-z0-9][a-z0-9:-]*", title))
        id_tokens = set(note_id.split("-"))
        raw_tokens = set(re.findall(r"[a-z0-9][a-z0-9:-]*", text))
        for token in raw_tokens:
            alias = TOPIC_ALIASES.get(token)
            if alias == note_id:
                score += 5.0
            if token in ACTION_ALIASES and note_id in ACTION_ALIASES[token]:
                score += 4.0
        for token in query_tokens:
            if token in title_tokens or token in id_tokens:
                score += 3.0
            elif token in primer:
                score += 2.0
        score += 4.0 * (bm25_raw[note_id] / max_bm25)
        if note["layer"] in decomposition["layer_hits"]:
            score += 2.0
        score += overview.get(note_id, 0.0)
        if query_vector and note_id in corpus.embeddings:
            score += 6.0 * max(cosine(query_vector, corpus.embeddings[note_id]), 0.0)
        scores[note_id] = score
    return scores


def ranked_ids(scores: dict[str, float]) -> list[str]:
    return sorted(scores, key=lambda note_id: (scores[note_id], note_id), reverse=True)


def topic_seeds(corpus: Corpus, topics: list[str]) -> list[str]:
    matched: list[str] = []
    for topic in topics:
        alias = TOPIC_ALIASES.get(topic, topic)
        for note_id, note in corpus.graph["concept_notes"].items():
            haystacks = {note_id, note["title"].lower(), note["layer"].lower(), alias}
            if topic in haystacks or alias == note_id:
                append_unique(matched, [note_id], corpus.graph)
    return matched


def select_seeds(
    corpus: Corpus,
    prompt: str,
    topics: list[str] | None = None,
    *,
    scores: dict[str, float] | None = None,
    extra_seeds: list[str] | None = None,
) -> list[str]:
    topics = topics or []
    scores = scores if scores is not None else hybrid_scores(corpus, prompt)
    seeds: list[str] = []
    append_unique(seeds, topic_seeds(corpus, topics), corpus.graph)
    decomposition = decompose_question(prompt)
    append_unique(seeds, decomposition["alias_hits"], corpus.graph)
    if extra_seeds:
        append_unique(seeds, extra_seeds, corpus.graph)
    append_unique(seeds, decomposition["action_hits"], corpus.graph)
    ranked = ranked_ids(scores)
    top = scores.get(ranked[0], 0.0) if ranked else 0.0
    floor = max(6.0, top * 0.72) if seeds else 4.0
    close = [note_id for note_id in ranked if scores[note_id] >= floor]
    append_unique(seeds, close, corpus.graph)
    if seeds:
        return seeds[:MAX_SEEDS]
    if prompt:
        return ["concrete", "helen-alice"]
    return ["concrete", "documentation", "helen-alice"]


def prerequisite_closure(graph: dict[str, Any], seeds: list[str]) -> list[str]:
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


def bounded_prerequisites(graph: dict[str, Any], seeds: list[str], keep: list[str]) -> list[str]:
    ordered_keep: list[str] = []
    append_unique(ordered_keep, keep, graph)
    frontier = list(seeds)
    seen = set(ordered_keep)
    while frontier and len(ordered_keep) < MAX_SELECTED:
        note_id = frontier.pop(0)
        if note_id not in graph["concept_notes"]:
            continue
        if note_id not in seen:
            ordered_keep.append(note_id)
            seen.add(note_id)
        for pred in graph["concept_notes"][note_id]["prerequisites"]:
            if pred not in seen:
                frontier.append(pred)
    selected = set(ordered_keep[:MAX_SELECTED])
    return [note_id for note_id in graph["order"] if note_id in selected]


def expand_related_notes(
    corpus: Corpus,
    seeds: list[str],
    scores: dict[str, float],
) -> tuple[list[str], list[str]]:
    related: list[str] = []
    append_unique(related, seeds, corpus.graph)
    named: list[str] = []
    for seed in list(seeds):
        append_unique(named, notes_named_in_text(corpus, corpus.body(seed)), corpus.graph)
    append_unique(related, named, corpus.graph)

    used: list[str] = []
    for note_id in list(seeds):
        for child in corpus.used_by_map.get(note_id, []):
            if child in related or child in used:
                continue
            if scores.get(child, 0.0) >= 6.0:
                used.append(child)
            if len(used) >= MAX_USED_BY:
                break
        if len(used) >= MAX_USED_BY:
            break

    seed_core = prerequisite_closure(corpus.graph, seeds)
    selected_ids = list(seed_core)
    append_unique(selected_ids, named, corpus.graph)
    if len(selected_ids) < MAX_SELECTED:
        append_unique(selected_ids, used, corpus.graph)
    if len(selected_ids) > MAX_SELECTED:
        selected_ids = selected_ids[:MAX_SELECTED]
        append_unique(selected_ids, seeds, corpus.graph)
        selected_ids = selected_ids[:MAX_SELECTED]
    selected = [note_id for note_id in corpus.graph["order"] if note_id in selected_ids]
    return selected, named


def iterate_walk(
    corpus: Corpus,
    seeds: list[str],
    scores: dict[str, float],
) -> tuple[list[str], list[str], list[str]]:
    selected, named = expand_related_notes(corpus, seeds, scores)
    return seeds[:MAX_SEEDS], selected, named


def candidate_catalogue(corpus: Corpus, scores: dict[str, float], limit: int = CANDIDATE_LIMIT) -> str:
    lines = []
    for note_id in ranked_ids(scores)[:limit]:
        note = corpus.note(note_id)
        primer = primer_of(corpus.body(note_id))
        lines.append(f"- `{note_id}` — {note['title']}: {primer}")
    return "\n".join(lines)


def retrieve(
    prompt: str,
    topics: list[str] | None = None,
    *,
    corpus: Corpus | None = None,
    query_vector: list[float] | None = None,
    extra_seeds: list[str] | None = None,
) -> dict[str, Any]:
    corpus = corpus or load_corpus()
    topics = topics or []
    scores = hybrid_scores(corpus, prompt, query_vector=query_vector)
    seeds = select_seeds(corpus, prompt, topics, scores=scores, extra_seeds=extra_seeds)
    walked_seeds, note_ids, named = iterate_walk(corpus, seeds, scores)
    candidates = ranked_ids(scores)[:CANDIDATE_LIMIT]
    mode = "hybrid"
    if query_vector and corpus.embeddings:
        mode = "hybrid-embeddings"
    return {
        "prompt": prompt,
        "topics": topics,
        "decomposition": decompose_question(prompt),
        "seeds": walked_seeds,
        "named": named,
        "concept_notes": note_ids,
        "paths": [f"docs/concept-notes/{note_id}.md" for note_id in note_ids],
        "candidates": candidates,
        "scores": {note_id: round(scores.get(note_id, 0.0), 4) for note_id in candidates},
        "mode": mode,
        "embedding_model": corpus.embedding_model if query_vector else "",
        "read_first": [
            "ARCHITECTURE_CHARTER.md",
            "docs/concept-notes/running-examples.md",
            "docs/concept-notes/documentation.md",
            "docs/concept_graph.json",
        ],
    }


def build_index_payload(corpus: Corpus | None = None) -> dict[str, Any]:
    corpus = corpus or make_corpus()
    notes = []
    for note_id in corpus.graph["order"]:
        note = corpus.note(note_id)
        notes.append(
            {
                "id": note_id,
                "title": note["title"],
                "layer": note["layer"],
                "prerequisites": note["prerequisites"],
                "used_by": corpus.used_by_map.get(note_id, []),
                "path": note["path"],
                "primer": primer_of(corpus.body(note_id)),
                "token_count": corpus.doc_len.get(note_id, 0),
            }
        )
    return {
        "concept_note_count": corpus.graph["concept_note_count"],
        "embedding_model": EMBEDDING_MODEL,
        "embedding_dimensions": EMBEDDING_DIMENSIONS,
        "notes": notes,
    }
