---
id: documentation
title: Documentation
layer: programme
prerequisites: [concrete]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
---

# Documentation

> **Concept Primer.** This repository documents CONCRETE as a graph of ConceptNotes. Static pages, the project generator, and a reader’s own AI tools all read that same graph. Secret keys stay outside the repository.

December tests a stronger documentation shape. **ConceptNote** is the December working name for one concept node. Each ConceptNote has a stable id, a layer, and prerequisites. The generated graph is `docs/concept_graph.json`. Running examples give those notes scenes to point at. Helen and Alice is one of those examples.

The public site is a hybrid. Static pages give overviews and the linked ConceptNotes. Each ConceptNote page is a bordered note. Beside the list, the page also shows a one-hop neighbourhood: the notes it depends on, and the notes that use it. The project generator answers a free-text question about this corpus. A copyable prompt lets a reader take a wider question to their own AI tool.

## How the pieces share the work

GitHub holds the repository. GitHub Pages holds the static pages. Those pages work when the author’s desktop is off.

The generator is a Python service. Locally it can run with uvicorn. In public it is meant to run on Modal. Modal receives the question and maps it onto ConceptNotes, including when the question uses ordinary wording rather than note titles. Hybrid search finds starting notes from titles, aliases, note text, and, when a Gemini key is available outside the repository, embeddings. It then walks the graph: prerequisites of those starting notes, notes named in their text, and a bounded set of one-hop used-by notes. After that it either stitches an offline draft or asks Gemini to write the answer. Gemini writes. Modal grounds.

A reader’s own AI tool does not need Modal or the author’s Gemini key. It can read the public ConceptNotes and follow the copyable prompt. On a clone, `python3 tools/retrieve.py` runs the same graph walk and prints the ConceptNotes to open.

```mermaid
flowchart LR
  notes[ConceptNotes in GitHub] --> pages[Static pages]
  notes --> modal[Generator on Modal]
  modal -->|key present| gemini[Gemini writes]
  modal -->|no key or busy| draft[Offline draft]
  notes --> own[Reader's own AI tool]
```

The repository feeds three readers: the static pages, the project generator, and a reader's own AI tool. Only the generator calls Gemini, and only when a key is present and the model answers.

## Stable names

A ConceptNote id is the stable name. `content-head` stays `content-head` while the prose grows. The public page path follows that id. Adding a ConceptNote does not move the old ones. If a public spelling later changes, the old path keeps a short pointer to the new one.

Working names such as Quantale may change. The concept stays. The id changes only when the public name really changes.

## Authoring and the coherence pass

Add or revise one ConceptNote at a time. Show the sources. Write the file after the author accepts the draft.

Each ConceptNote keeps one concept, a filename stem that matches the id, the required frontmatter, the spellings fixed by the charter, and a Concept Primer. By default it also includes a running example. That default can be overridden. A note may link to one example, or to several, when those scenes show the concept. Helen and Alice is one running example. It remains the default `example_scene` and the September lab beat. A note may depend only on notes in the same layer or a layer listed before it. ConceptNotes do not carry reader personas.

The optional frontmatter field `stability` is `musing`, `candidate`, or `core`. An omitted value is treated as `candidate`, with a warning. A `core` note must not depend on a `musing` note.

When a ConceptNote is drafted, added, or revised, check it in four ways:

1. **Graph.** The id, layer, prerequisites, and stability must be valid. A prerequisite must exist. The graph must stay acyclic. `tools/build_graph.py` rejects a missing prerequisite, a cycle, an unknown layer, a prerequisite from a layer listed after it, an unknown stability value, and a `core` note that depends on a `musing` note.
2. **Other ConceptNotes.** If the draft disagrees with a note already in `docs/concept-notes/`, the existing ConceptNote wins until the author chooses to change it. Name the clash. Leave the neighbour unchanged until that choice is made.
3. **Sources.** Label September lab facts, December documentation, the programme site, and the consulted papers apart. If those sources disagree, say so in the note, or name the disagreement. This prototype works on the whole foundation together.
4. **Open points.** If the sources do not settle a point, say so. Do not invent architecture.

After the file is written, run `python3 tools/retrieve.py --paths` with an ordinary question that should find the note. Check that the walk brings the right neighbours. The next retrieve or generator run refreshes the graph, retrieval index, embeddings, and site.

## Figures and diagrams

Use a diagram when it explains a ConceptNote better than prose alone. Prefer these forms, in order:

1. **Mermaid, whenever the diagram can be drawn that way.** Write it as a fenced `mermaid` block in the Markdown. The text stays readable in the repository, in `llms.txt`, and to a reader's own AI tool. The site draws it in the browser, in the light or dark theme. Tap or click the drawn diagram to open it full size. Then pinch or scroll to zoom, drag to move, and Close to return to the note.
2. **SVG, whenever possible, for anything Mermaid cannot draw.** SVG stays sharp at any size and is small to store.
3. **Screenshots and other raster images, from time to time,** when the thing to show is a real screen or photograph.

Keep image files in `docs/images/`. Place an image on its own line as an exclamation mark, then the description in square brackets, then the path in round brackets, for example `images/name.svg` under `docs/`. The description becomes the caption and the alt text. Every figure needs a sentence or two of prose beside it saying what it shows, because the generator and some readers see only the text. Do not put a claim only in a figure.

## How to use this corpus

When you return to this project and need to remember how it works:

1. Read this ConceptNote, then `ARCHITECTURE_CHARTER.md` and the [Running examples](running-examples.html) ConceptNote.
2. Open the ConceptNote index. Follow the neighbourhood on a note: depends-on and used-by, one hop away.
3. Ask the generator a question about this corpus, run `python3 tools/retrieve.py` with the question, or copy the outside-AI prompt and add your question.
4. If a generated answer and a ConceptNote disagree, the ConceptNote wins. Update the ConceptNote. Run the coherence pass. The next retrieve or generator run refreshes the graph, retrieval index, embeddings, and site. Embedding rebuilds reuse unchanged ConceptNotes. A first full embedding pass may take a long time when the corpus is large.
5. After changing `site/styles.css` or `site/diagrams.js`, bump `ASSET_VERSION` in `tools/build_site.py` and rebuild the site. A phone may otherwise keep an old cached copy of those files.
6. Keep September in `sep_26_concrete`. Do not edit that tree from this repository.

A useful reminder question is: “What does this December repository document, and where does a CONCRETE claim live?”

## Secret keys

Secret keys stay out of the repository altogether. `.gitignore` is a safety net, not the plan.

- Do not create `.env`, `secrets.env`, or any key file inside this tree.
- Do not paste a key into Markdown, HTML, JavaScript, a commit, a chat log stored in the repo, or `site/`.
- Local live generation reads `GEMINI_API_KEY` from the process environment, or from a secrets file outside the repository. The default outside path is `~/.config/concrete-dec-26/secrets.env`. `CONCRETE_SECRETS_FILE` may name another outside path.
- The engine refuses to load a secrets file that sits inside the repository.
- Public deploy stores the same key as a Modal secret named `gemini-api-key`. The static site never receives the key.
- `python3 tools/check_secrets.py` fails if a key file or a live-looking key appears in the tree.

The website has no logins. Readers never paste a key. Rotate a leaked key in Google AI Studio, replace the outside file or Modal secret, and treat the old key as dead.

## Tie-in to running examples

By default a ConceptNote includes a running example. A reminder can start from Helen founding the circle and Alice authoring an object, then walk to ContentHead and authority. A measurements question can start from North Sea Drift. The documentation ConceptNote is the place to ask how the corpus itself works.
