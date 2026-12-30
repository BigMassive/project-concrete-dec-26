# Agent notes

This repository is a documentation test for CONCRETE. September remains in `sep_26_concrete`. Do not edit that tree from here.

## Read first

1. `ARCHITECTURE_CHARTER.md`
2. `docs/concept-notes/running-examples.md`
3. `docs/concept-notes/documentation.md`
4. `docs/concept_graph.json`

## Graph walk

A CONCRETE question may use ordinary wording rather than ConceptNote titles. Run `python3 tools/retrieve.py --paths` with the question, then open every listed file. The retriever refreshes the graph and index if a ConceptNote was added or changed, then maps the question onto ConceptNotes and walks prerequisites, notes named in those notes, and a bounded set of used-by notes. If the retriever is unavailable, do that walk by hand. Bring those concepts together. Example: “Can Alice change Helen’s document?” needs Helen and Alice, principal, authority, and ContentHead.

## Authority

- `docs/concept-notes/` is the authority for CONCRETE claims.
- Keep September spellings: DID, ContentHead, principal, Wendy-link, Circle of Trust, Helen, Alice. December uses **authority** for the grant one user gives another, and **capability** for the seL4 token.
- Working names such as Quantale may change. Say when a spelling is provisional.
- If the corpus does not cover a question, say so. Do not invent architecture.
- ConceptNotes do not carry reader personas. If a question asks for a manner of explanation, adapt the answer and keep the ConceptNote facts.

## Authoring

Add or revise one ConceptNote at a time. Show the sources in the chat coherence pass. Write the file after the author accepts the draft. The full pass is in `docs/concept-notes/documentation.md`.

ConceptNotes and drafts stand alone. Do not cite or re-reference source material in the note itself. Describe the concept. Link other ConceptNotes. Keep source labels in the chat, not in the file.

When a ConceptNote is drafted, added, or revised, check it against:

1. The graph: valid id, layer, prerequisites, and stability; no missing note; no cycle; no later-layer prerequisite; no `core` note depending on a `musing` note.
2. The other ConceptNotes: if the draft disagrees, the existing note wins until the author chooses to change it. Name the clash.
3. The sources: label September lab facts, December documentation, the programme site, and the consulted papers apart. If those sources disagree, say so. This prototype works on the whole foundation together.
4. Open points: if the sources do not settle a point, say so. Do not invent architecture.

After the file is written, run `python3 tools/retrieve.py --paths` with an ordinary question that should find the note, and check that the walk brings the right neighbours.

## Secrets

Secret keys stay outside this repository. Do not create `.env` or any key file in the tree. Do not paste a key into a tracked file.
