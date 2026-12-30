---
id: data-object
title: Data
layer: objects
prerequisites: [did]
conformance_tiers: [slice]
lean4_modules: [Concrete.Core]
example_scene: helen-alice
---

# Data

> **Concept Primer.** Data is the same commit and the same content blob as information, without a read tree or a write tree. Access is an authority. A principal-facing read returns a marker.

The split matters because some objects are machinery of the circle rather than a document with a reader list. D1–D5 are data. A workspace layout is data. A user directory entry `{public_key, username}` is data. Running a workspace is gated by authority. The picture is not the authority record.

A data blob still carries bytes and a `describes` citation, except the foundation’s first commit. Updating data writes a new commit and moves the same DID’s ContentHead. A reader who may read the name may walk ancestors. The live head stays put.

September’s temporary debugging grant put `everyone` on the read tree of Wendy-links that end on early data. That grant is labelled. It is not the long-term access rule for data. The long-term rule is the authority.

D3 does not gain a read tree “for convenience”. A data GET does not return the payload the way an information GET does. A leaked workspace CID is an authority question, not a public document.

## Tie-in to running examples

When Helen admits Alice, D1 and D3 change. Those writes are data mutates. Alice’s later discovery uses D5. None of those objects is Alice’s authored information. Mixing the two kinds is how a briefing starts promising payload reads the authority check never granted.
