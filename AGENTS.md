# Agent notes

This repository is a documentation test for CONCRETE. September remains in `sep_26_concrete`. Do not edit that tree from here.

## Read first

1. `ARCHITECTURE_CHARTER.md`
2. `RUNNING_EXAMPLE.md`
3. `docs/concept-notes/documentation.md`
4. `docs/concept_graph.json`

## Graph walk

A CONCRETE question may use ordinary wording rather than ConceptNote titles. Run `python3 tools/retrieve.py --paths` with the question, then open every listed file. The retriever refreshes the graph and index if a ConceptNote was added or changed, then maps the question onto ConceptNotes and walks prerequisites, notes named in those notes, and a bounded set of used-by notes. If the retriever is unavailable, do that walk by hand. Bring those concepts together. Example: “Can Alice change Helen’s document?” needs Helen and Alice, principal, capability, and ContentHead.

## Authority

- `docs/concept-notes/` is the authority for CONCRETE claims.
- Keep September spellings: DID, ContentHead, principal, capability, Wendy-link, Circle of Trust, Helen, Alice.
- Working names such as Quantale may change. Say when a spelling is provisional.
- If the corpus does not cover a question, say so. Do not invent architecture.
- ConceptNotes do not carry reader personas. If a question asks for a manner of explanation, adapt the answer and keep the ConceptNote facts.

## Secrets

Secret keys stay outside this repository. Do not create `.env` or any key file in the tree. Do not paste a key into a tracked file.
