---
id: nested-information
title: Nested information
layer: objects
prerequisites: [info-object, wendy-link]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
stability: candidate
---

# Nested information

> **Concept Primer.** Nested information is one subject shown at more than one tightness. A wider audience sees a looser wording. A tighter audience sees more. The two wordings are two information objects, with two reader lists and two keys. [Wendy-links](wendy-link.html) join the tighter parts to the looser parts, on the tighter side only, so the wider audience is not told that the tighter wording exists.

One information commit has one read tree. That is the [need-to-know](need-to-know.html) rule for information: who is in, and who is out. A single object cannot honestly carry two reader lists. If a report has a public paragraph and a tighter sentence, those cannot share one object and still keep the tighter sentence from the wider audience.

So nested information uses one root per readership. The looser root is the whole document for the wider audience. The tighter root stores only the parts that differ. Anyone on a tighter read list is also on every looser list. A tighter reader can open the looser document, and can assemble the tighter document by following the links. A further level links one step down.

## Why this is a security fact

If the looser object named the tighter object, every wider reader would learn that a tighter wording exists. A named CID leaks existence even when the bytes are locked. Nested information therefore keeps the tighter name off the looser object, off the looser parts, and off discovery for people who may not see it.

The Wendy-link that joins a tighter part to the looser part is recorded on the tighter side only. Its reader list is the tighter readership. Its key is the tighter object’s key. Creating that tie needs write on the tighter root and read of the looser part. It does not write a background entry on the looser object.

A default Wendy-link still writes both ends when the caller does not ask for one side. Nested information is the exception: tighter side only.

## Wendy-links and points

A [Wendy-link](wendy-link.html) is a first-class citation, not a hyperlink. An end is `{DID, commit CID}`, and may also name a point: a part, a chunk, or a path inside that commit. An omitted point is the whole commit. A passage is several point links.

For nested information, a Wendy-link can tie one sentence in the tighter wording to the same slot in the looser wording. A second sentence is a second link. Those links are how a tighter reader walks from the parts they may see to the parts they may also see in the wider document.

The link keeps the version that was current when it was written. A later edit does not silently rewrite the citation.

## Keys

[K_DAG](k-dag.html) is the key that locks one named object. Nested information needs a separate key for each readership root. A wider reader who holds the looser key must not recover the tighter key. Shared paragraphs and a sensitive sentence do not share a key. Structural sharing stops at the key boundary.

The lock is not the reader list. The reader list says who may ask. The key makes the stored bytes useless without it.

## What this note does not settle

Audiences that do not nest, the product encoding of a part, and whether a later locator may name a range or a subgraph are still open. A range inside one object would still sit inside that object’s one reader list. It would not be an access boundary.

Need-to-know currently leaves nested readerships open. This draft is the nested-information account. The live Wendy-link note already records the tighter-side background entry.

## Tie-in to running examples

Alice’s information object in [Helen and Alice](helen-alice.html) is one wording with one reader list. The current scene does not yet show a tighter sentence nested inside a wider report.

[North Sea Drift](north-sea-drift.html) already needs Gamma to share a wider bound without publishing classified sensor resolution. Nested information is one way to keep those two wordings apart: a looser envelope for the parties who may see it, and a tighter fact for the parties who may see more, without telling the wider audience that the tighter fact exists.
