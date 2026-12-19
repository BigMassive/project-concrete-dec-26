---
id: data-object
title: Data
layer: objects
audiences: [architect, implementer, security, operator]
prerequisites: [did]
conformance_tiers: [slice]
lean4_modules: [Concrete.Core]
example_scene: helen-alice
---

# Data

> **Concept Primer.** Data is the same commit and the same content blob as information, without a read tree or a write tree. Access is a capability. A principal-facing read returns a marker.

The split matters because some objects are machinery of the circle rather than a document with a reader list. D1–D5 are data. A workspace layout is data. A user directory entry `{public_key, username}` is data. Running a workspace is cap-gated. The picture is not the authority record.

A data blob still carries bytes and a `describes` citation, except the foundation’s first commit. Updating data writes a new commit and moves the same DID’s ContentHead. A reader who may read the name may walk ancestors. The live head stays put.

September’s temporary debugging grant put `everyone` on the read tree of Wendy-links that end on early data. That grant is labelled. It is not the long-term access rule for data. The long-term rule is the capability.

Implementers should not add a read tree to D3 “for convenience”. Operators should not expect a data GET to return the payload the way an information GET does. Security readers should treat a leaked workspace CID as a capability question, not as a public document.

## Tie-in to Helen and Alice

When Helen admits Alice, D1 and D3 change. Those writes are data mutates. Alice’s later discovery uses D5. None of those objects is Alice’s authored information. Mixing the two kinds is how a briefing starts promising payload reads the capability check never granted.
