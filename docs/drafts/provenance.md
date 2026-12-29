---
id: provenance
title: Provenance
layer: objects
prerequisites: [content-head, wendy-link]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
stability: candidate
---

# Provenance

> **Concept Primer.** Provenance is the recorded history of where bytes came from, which commit was current, and what later used them. Overwriting in place destroys that history. A citation names a DID and the commit that was current when the citation was written.

September already keeps history: a mutate writes a new commit, the parent is the previous commit, and a Wendy-link keeps the commit CID from link time. Briefing slides: data is provenance-tracked so the mesh can say where it came from and what later used it. The consulted papers: valid time and processing time stay distinct, so an echo is not mistaken for a new observation.

Ground truth still splits the stores: Identity holds the live head; IPFS holds the bytes. Provenance is the walk across those facts. It is not a second live head.

The sources do not settle a full provenance log, a use-trace, or an echo check. This note names the duty. It does not invent the record format.

## Tie-in to Helen and Alice

Alice’s Wendy-link cites `{DID, commit CID}` so the version she attached stays named after the head moves on. If a later reader only sees the live plaque, provenance has been dropped. A restart that reloads G is asking what is true now. That is a different question from what Alice cited then.
