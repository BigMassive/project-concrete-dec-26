#!/usr/bin/env python3
"""Retrieve the ConceptNotes a question needs, then print the graph walk."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from backend.retrieve import load_corpus, retrieve  # noqa: E402


def live_retrieve(prompt: str, topics: list[str]) -> dict:
    from backend.engine import retrieve_for_request

    return retrieve_for_request({"prompt": prompt, "topics": topics}, live=True)


def format_text(result: dict) -> str:
    lines = [
        "Read first:",
        *[f"- {path}" for path in result["read_first"]],
        "",
        f"Retrieval mode: {result['mode']}",
        "Seeds: " + (", ".join(result["seeds"]) or "(none)"),
        "Selected ConceptNotes:",
    ]
    for note_id, path in zip(result["concept_notes"], result["paths"]):
        lines.append(f"- {path}  ({note_id})")
    lines.extend(
        [
            "",
            "Open those notes. ConceptNotes are the authority. If the corpus does not cover the question, say so.",
        ]
    )
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description="Retrieve ConceptNotes for a documentation question.")
    parser.add_argument("question", nargs="+", help="Question text")
    parser.add_argument("--topic", action="append", default=[], help="Optional topic hint")
    parser.add_argument("--json", action="store_true", help="Print the full retrieval record")
    parser.add_argument("--paths", action="store_true", help="Print only the ConceptNote paths to open")
    parser.add_argument(
        "--live",
        action="store_true",
        help="Use embeddings and Gemini seed selection when a key is available outside the repository.",
    )
    parser.add_argument(
        "--offline",
        action="store_true",
        help="Use hybrid lexical retrieval and the graph walk only.",
    )
    args = parser.parse_args()
    prompt = " ".join(args.question).strip()
    topics = [topic.strip().lower() for topic in args.topic if topic.strip()]
    try:
        load_corpus(refresh=True)
        if args.live and not args.offline:
            result = live_retrieve(prompt, topics)
        else:
            result = retrieve(prompt, topics)
    except (OSError, RuntimeError, ValueError) as exc:
        print(f"retrieve failed: {exc}", file=sys.stderr)
        return 1
    if args.json:
        print(json.dumps(result, indent=2))
    elif args.paths:
        for path in result["read_first"] + result["paths"]:
            print(path)
    else:
        print(format_text(result), end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
