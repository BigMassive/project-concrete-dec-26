#!/usr/bin/env python3
"""Render static overview and ConceptNote pages into site/ from the Markdown corpus."""

from __future__ import annotations

import html
import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
CONCEPT_NOTES_DIR = ROOT / "docs" / "concept-notes"
OVERVIEWS_DIR = ROOT / "docs" / "overviews"
EXAMPLES_DIR = ROOT / "docs" / "examples"
IMAGES_DIR = ROOT / "docs" / "images"
GRAPH_PATH = ROOT / "docs" / "concept_graph.json"
CORPUS = SITE / "corpus"
MERMAID_SRC = "https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.min.js"
# Bump when styles.css or diagrams.js change, so phones do not keep an old cached copy.
ASSET_VERSION = "14"

LAYER_TITLES = {
    "programme": "Programme",
    "names": "Names and people",
    "objects": "Objects",
    "authority": "Authority",
    "conceptual": "Conceptual working names",
    "scene": "Veneer and scene",
    "node-track": "Node isolation, networking, and formal track",
}

OVERVIEW_ORDER = (
    "programme",
    "names-and-objects",
    "authority",
    "scene",
    "conceptual",
    "node-track",
)

# Old public ids keep a short pointer after a rename.
RENAMED_NOTES = {
    "bootstrap-capability": "bootstrap-authority",
}


def strip_frontmatter(text: str) -> str:
    if text.startswith("---"):
        parts = text.split("---", 2)
        if len(parts) == 3:
            return parts[2].strip()
    return text.strip()


def inline(text: str) -> str:
    escaped = html.escape(text)
    escaped = re.sub(r"`([^`]+)`", r"<code>\1</code>", escaped)
    escaped = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", escaped)
    escaped = re.sub(
        r"\[([^\]]+)\]\(([^)]+)\)",
        lambda match: f'<a href="{html.escape(rewrite_href(match.group(2)))}">{match.group(1)}</a>',
        escaped,
    )
    return escaped


def rewrite_image_src(src: str) -> str:
    if src.startswith(("http://", "https://")):
        return src
    if src.startswith("docs/images/"):
        return "../" + src[len("docs/"):]
    if src.startswith("../images/"):
        return src
    if src.startswith("images/"):
        return "../" + src
    return src


def figure(alt: str, src: str) -> str:
    caption = f"<figcaption>{inline(alt)}</figcaption>" if alt else ""
    return (
        f'<figure class="note-figure"><img src="{html.escape(rewrite_image_src(src))}" '
        f'alt="{html.escape(alt)}" loading="lazy"/>{caption}</figure>'
    )


def rewrite_href(href: str) -> str:
    if href.startswith("http://") or href.startswith("https://"):
        return href
    if href.endswith(".md"):
        name = Path(href).name
        if "/examples/" in href or href.startswith("../examples/") or href.startswith("docs/examples/"):
            prefix = "../corpus/examples/" if href.startswith("../") else "corpus/examples/"
            return f"{prefix}{name}"
        if (
            "/concept-notes/" in href
            or href.startswith("../concept-notes/")
            or href.startswith("docs/concept-notes/")
        ):
            stem = Path(href).stem
            prefix = "../concept-notes/" if href.startswith("../") else "concept-notes/"
            return f"{prefix}{stem}.html"
        if href.startswith("../../"):
            return "../corpus/" + Path(href).name
    return href


def markdown_to_html(markdown: str) -> str:
    lines = markdown.replace("\r\n", "\n").split("\n")
    out: list[str] = []
    paragraph: list[str] = []
    in_list = False
    in_olist = False
    in_quote = False
    fence: str | None = None
    fence_lines: list[str] = []

    def flush_paragraph() -> None:
        nonlocal paragraph
        if paragraph:
            out.append(f"<p>{inline(' '.join(paragraph))}</p>")
            paragraph = []

    def close_fence() -> None:
        nonlocal fence, fence_lines
        code = html.escape("\n".join(fence_lines))
        if fence == "mermaid":
            out.append(f'<pre class="mermaid">{code}</pre>')
        else:
            css = f' class="language-{html.escape(fence)}"' if fence else ""
            out.append(f"<pre><code{css}>{code}</code></pre>")
        fence = None
        fence_lines = []

    def close_list() -> None:
        nonlocal in_list, in_olist
        if in_list:
            out.append("</ul>")
            in_list = False
        if in_olist:
            out.append("</ol>")
            in_olist = False

    def close_quote() -> None:
        nonlocal in_quote
        if in_quote:
            out.append("</blockquote>")
            in_quote = False

    for line in lines:
        if fence is not None:
            if line.strip() == "```":
                close_fence()
            else:
                fence_lines.append(line)
            continue
        if line.startswith("```"):
            flush_paragraph()
            close_list()
            close_quote()
            fence = line[3:].strip().lower()
            fence_lines = []
            continue
        image = re.fullmatch(r"!\[([^\]]*)\]\(([^)\s]+)\)", line.strip())
        if image:
            flush_paragraph()
            close_list()
            close_quote()
            out.append(figure(image.group(1), image.group(2)))
            continue
        if not line.strip():
            flush_paragraph()
            close_list()
            close_quote()
            continue
        if line.startswith("> "):
            flush_paragraph()
            close_list()
            if not in_quote:
                out.append("<blockquote>")
                in_quote = True
            out.append(f"<p>{inline(line[2:])}</p>")
            continue
        close_quote()
        if line.startswith("### "):
            flush_paragraph()
            close_list()
            out.append(f"<h3>{inline(line[4:])}</h3>")
            continue
        if line.startswith("## "):
            flush_paragraph()
            close_list()
            out.append(f"<h2>{inline(line[3:])}</h2>")
            continue
        if line.startswith("# "):
            flush_paragraph()
            close_list()
            out.append(f"<h1>{inline(line[2:])}</h1>")
            continue
        if line.startswith("- "):
            flush_paragraph()
            if in_olist:
                close_list()
            if not in_list:
                out.append("<ul>")
                in_list = True
            out.append(f"<li>{inline(line[2:])}</li>")
            continue
        numbered = re.match(r"^\d+\.\s+(.*)$", line)
        if numbered:
            flush_paragraph()
            if in_list:
                close_list()
            if not in_olist:
                out.append("<ol>")
                in_olist = True
            out.append(f"<li>{inline(numbered.group(1))}</li>")
            continue
        close_list()
        paragraph.append(line.strip())
    if fence is not None:
        close_fence()
    flush_paragraph()
    close_list()
    close_quote()
    return "\n".join(out)


def diagram_scripts(body: str, prefix: str) -> str:
    if 'class="mermaid"' not in body:
        return ""
    return (
        f'\n  <script src="{MERMAID_SRC}"></script>'
        f'\n  <script src="{prefix}diagrams.js?v={ASSET_VERSION}"></script>'
    )


def page(title: str, body: str, *, depth: int = 0, body_class: str = "") -> str:
    prefix = "../" * depth
    class_attr = f' class="{html.escape(body_class)}"' if body_class else ""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8"/>
  <meta name="viewport" content="width=device-width, initial-scale=1"/>
  <title>{html.escape(title)} · Project CONCRETE (December 26 Prototype)</title>
  <link rel="icon" href="{prefix}favicon.ico" sizes="any"/>
  <link rel="icon" type="image/png" href="{prefix}icons/favicon-32.png" sizes="32x32"/>
  <link rel="apple-touch-icon" href="{prefix}icons/apple-touch-icon.png"/>
  <meta name="color-scheme" content="light dark"/>
  <link rel="stylesheet" href="{prefix}styles.css?v={ASSET_VERSION}"/>
  <link rel="describedby" href="{prefix}llms.txt"/>
  <script src="{prefix}theme.js?v={ASSET_VERSION}"></script>{diagram_scripts(body, prefix)}
</head>
<body{class_attr}>
  <header class="masthead">
    <p class="kicker"><img class="brand-mark" src="{prefix}icons/concrete-icon.png" alt="" width="20" height="20"/>CONCRETE documentation</p>
    <nav class="nav">
      <a href="{prefix}index.html">Home</a>
      <a href="{prefix}concept-notes/index.html">ConceptNotes</a>
      <a href="{prefix}overviews/programme.html">Overviews</a>
      <a href="{prefix}concept-notes/documentation.html">How this works</a>
      <a href="{prefix}local-ai.html">Ask</a>
      <a href="https://discord.gg/EcwSFyThea">Discord</a>
    </nav>
  </header>
  <main>
{body}
  </main>
  <footer>
    <p>Grounded in the December concept graph. No accounts, no comments. Secret keys stay outside this repository. Discussion is on <a href="https://discord.gg/EcwSFyThea">Discord</a>.</p>
  </footer>
</body>
</html>
"""


def note_slip(note_id: str, graph: dict, *, depth: int) -> str:
    prefix = "../" * depth
    note = graph["concept_notes"][note_id]
    layer = LAYER_TITLES.get(note["layer"], note["layer"])
    return (
        f'<a class="note-slip" href="{prefix}concept-notes/{note_id}.html">'
        f'<span class="note-slip-title">{html.escape(note["title"])}</span>'
        f'<span class="note-slip-meta"><code>{html.escape(note_id)}</code> · {html.escape(layer)}</span>'
        f"</a>"
    )


def note_slip_list(ids: list[str], graph: dict, *, depth: int) -> str:
    if not ids:
        return "<p class=\"muted\">None.</p>"
    items = [f"<li>{note_slip(note_id, graph, depth=depth)}</li>" for note_id in ids]
    return '<ul class="note-slip-list">\n' + "\n".join(items) + "\n</ul>"


def neighbourhood(note_id: str, note: dict, graph: dict, *, depth: int) -> str:
    layer = LAYER_TITLES.get(note["layer"], note["layer"])
    return "\n".join(
        [
            '<section class="neighbourhood" aria-labelledby="neighbourhood-heading">',
            '<h2 id="neighbourhood-heading">Nearby ConceptNotes</h2>',
            '<p class="muted">One hop away: notes this ConceptNote depends on, and notes that use it.</p>',
            '<div class="neighbourhood-map">',
            '<div class="neighbourhood-col neighbourhood-in">',
            "<h3>Depends on</h3>",
            note_slip_list(note["prerequisites"], graph, depth=depth),
            "</div>",
            '<div class="neighbourhood-current">',
            '<p class="kicker">This note</p>',
            f'<p class="neighbourhood-current-title">{html.escape(note["title"])}</p>',
            f'<p class="note-slip-meta"><code>{html.escape(note_id)}</code> · {html.escape(layer)}</p>',
            "</div>",
            '<div class="neighbourhood-col neighbourhood-out">',
            "<h3>Used by</h3>",
            note_slip_list(used_by(graph, note_id), graph, depth=depth),
            "</div>",
            "</div>",
            "</section>",
        ]
    )


def used_by(graph: dict, note_id: str) -> list[str]:
    found = []
    for other_id, note in graph["concept_notes"].items():
        if note_id in note["prerequisites"]:
            found.append(other_id)
    return [other_id for other_id in graph["order"] if other_id in found]


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def copy_corpus() -> None:
    if CORPUS.exists():
        shutil.rmtree(CORPUS)
    CORPUS.mkdir(parents=True)
    shutil.copy2(ROOT / "ARCHITECTURE_CHARTER.md", CORPUS / "ARCHITECTURE_CHARTER.md")
    shutil.copy2(GRAPH_PATH, CORPUS / "concept_graph.json")
    index_path = ROOT / "docs" / "concept_index.json"
    if index_path.is_file():
        shutil.copy2(index_path, CORPUS / "concept_index.json")
    notes_out = CORPUS / "concept-notes"
    notes_out.mkdir()
    for path in sorted(CONCEPT_NOTES_DIR.glob("*.md")):
        shutil.copy2(path, notes_out / path.name)
    overviews_out = CORPUS / "overviews"
    overviews_out.mkdir()
    for path in sorted(OVERVIEWS_DIR.glob("*.md")):
        shutil.copy2(path, overviews_out / path.name)
    examples_out = CORPUS / "examples"
    examples_out.mkdir()
    if EXAMPLES_DIR.is_dir():
        for path in sorted(EXAMPLES_DIR.glob("*.md")):
            shutil.copy2(path, examples_out / path.name)
    site_images = SITE / "images"
    if site_images.exists():
        shutil.rmtree(site_images)
    if IMAGES_DIR.is_dir():
        shutil.copytree(IMAGES_DIR, site_images)
        corpus_images = CORPUS / "images"
        shutil.copytree(IMAGES_DIR, corpus_images)


def build_llms(graph: dict) -> str:
    lines = [
        "# Project CONCRETE (December 26 Prototype)",
        "",
        "> Documentation test for CONCRETE. ConceptNotes are the authority. Working names may change. Secret keys are not in this repository.",
        "",
        "Start with the charter, the running examples, and the documentation ConceptNote.",
        "",
        "## Core",
        "",
        "- [Architecture charter](corpus/ARCHITECTURE_CHARTER.md): Canonical words and layers",
        "- [Running examples](corpus/concept-notes/running-examples.md): Root concept for the running examples",
        "- [Helen and Alice](corpus/examples/helen-alice.md): One running example",
        "- [Documentation](corpus/concept-notes/documentation.md): How this corpus works, including reminders and secret keys",
        "- [Concept graph](corpus/concept_graph.json): ConceptNote ids, layers, and prerequisites",
        "- [Concept index](corpus/concept_index.json): Retrieval index for ConceptNote titles, layers, and neighbourhoods",
        "",
        "## Overviews",
        "",
    ]
    for name in OVERVIEW_ORDER:
        lines.append(f"- [{name}](corpus/overviews/{name}.md)")
    lines.extend(["", "## ConceptNotes", ""])
    for note_id in graph["order"]:
        title = graph["concept_notes"][note_id]["title"]
        lines.append(f"- [{title}](corpus/concept-notes/{note_id}.md): `{note_id}`")
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    if not GRAPH_PATH.is_file():
        print("build_site failed: run python tools/build_graph.py first", file=sys.stderr)
        return 1
    graph = json.loads(GRAPH_PATH.read_text(encoding="utf-8"))
    copy_corpus()

    index_items = []
    for layer, title in LAYER_TITLES.items():
        ids = [note_id for note_id in graph["order"] if graph["concept_notes"][note_id]["layer"] == layer]
        if not ids:
            continue
        index_items.append(f"<h2>{html.escape(title)}</h2>")
        index_items.append(note_slip_list(ids, graph, depth=1))
    write(
        SITE / "concept-notes" / "index.html",
        page(
            "ConceptNotes",
            "<h1>ConceptNotes</h1>\n<p>Each ConceptNote is one concept. Open a note, then follow its one-hop neighbourhood.</p>\n"
            + "\n".join(index_items),
            depth=1,
            body_class="page-note",
        ),
    )

    for note_id, note in graph["concept_notes"].items():
        body = strip_frontmatter((CONCEPT_NOTES_DIR / f"{note_id}.md").read_text(encoding="utf-8"))
        related = [
            '<article class="note-card">',
            f'<p class="meta-line"><strong>Id:</strong> <code>{note_id}</code> · <strong>Layer:</strong> {html.escape(note["layer"])}</p>',
            markdown_to_html(body),
            "</article>",
            neighbourhood(note_id, note, graph, depth=1),
        ]
        write(
            SITE / "concept-notes" / f"{note_id}.html",
            page(note["title"], "\n".join(related), depth=1, body_class="page-note"),
        )

    live_ids = set(graph["concept_notes"])
    notes_dir = SITE / "concept-notes"
    for path in notes_dir.glob("*.html"):
        if path.stem != "index" and path.stem not in live_ids and path.stem not in RENAMED_NOTES:
            path.unlink()
    for old_id, new_id in RENAMED_NOTES.items():
        if new_id not in live_ids:
            continue
        title = graph["concept_notes"][new_id]["title"]
        write(
            notes_dir / f"{old_id}.html",
            page(
                title,
                (
                    f"<h1>{html.escape(title)}</h1>\n"
                    f"<p>This ConceptNote is now <a href=\"{html.escape(new_id)}.html\">"
                    f"<code>{html.escape(new_id)}</code></a>.</p>"
                ),
                depth=1,
                body_class="page-note",
            ),
        )
        (CORPUS / "concept-notes" / f"{old_id}.md").write_text(
            f"# Moved\n\nThis ConceptNote is now [`{new_id}`]({new_id}.md).\n",
            encoding="utf-8",
        )

    live_overviews = set(OVERVIEW_ORDER)
    overviews_html = SITE / "overviews"
    if overviews_html.is_dir():
        for path in overviews_html.glob("*.html"):
            if path.stem not in live_overviews:
                path.unlink()
    for name in OVERVIEW_ORDER:
        source = OVERVIEWS_DIR / f"{name}.md"
        body = markdown_to_html(source.read_text(encoding="utf-8"))
        write(SITE / "overviews" / f"{name}.html", page(name, body, depth=1))

    write(SITE / "llms.txt", build_llms(graph))
    root_llms = [
        "# Project CONCRETE (December 26 Prototype)",
        "",
        "> Documentation test for CONCRETE. ConceptNotes are the authority. Working names may change. Secret keys are not in this repository.",
        "",
        "Start with the charter, the running examples, and the documentation ConceptNote.",
        "",
        "## Core",
        "",
        "- [Architecture charter](ARCHITECTURE_CHARTER.md): Canonical words and layers",
        "- [Running examples](docs/concept-notes/running-examples.md): Root concept for the running examples",
        "- [Helen and Alice](docs/examples/helen-alice.md): One running example",
        "- [Documentation](docs/concept-notes/documentation.md): How this corpus works, including reminders and secret keys",
        "- [Concept graph](docs/concept_graph.json): ConceptNote ids, layers, and prerequisites",
        "- [Concept index](docs/concept_index.json): Retrieval index for ConceptNote titles, layers, and neighbourhoods",
        "",
        "## Overviews",
        "",
    ]
    for name in OVERVIEW_ORDER:
        root_llms.append(f"- [{name}](docs/overviews/{name}.md)")
    root_llms.extend(["", "## ConceptNotes", ""])
    for note_id in graph["order"]:
        title = graph["concept_notes"][note_id]["title"]
        root_llms.append(f"- [{title}](docs/concept-notes/{note_id}.md): `{note_id}`")
    root_llms.append("")
    write(ROOT / "llms.txt", "\n".join(root_llms))
    print(f"wrote site pages for {graph['concept_note_count']} ConceptNotes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
