---
id: wendy-link
title: Wendy-link
layer: objects
audiences: [architect, implementer, operator, formalist, newcomer]
prerequisites: [info-object, data-object]
conformance_tiers: [slice]
lean4_modules: []
example_scene: helen-alice
---

# Wendy-link

> **Concept Primer.** A Wendy-link is an information object. Its foreground links entry is `wendy` plus one or two `{DID, commit CID}` ends, and an optional point. A leaf has one end and text. A relationship has two ends. It is not a hyperlink.

The CID on an end is that name’s ContentHead commit at link time. The link keeps the version the user attached after the name moves on. The same entry is stored on each end, except a nested readership pair, which stores the background entry on the tighter side only. A passage is several point links.

Discovery draws an edge from the Wendy-link node to each end and shades the edge when the citation’s commit sits behind the live head. Walking Wendy-links from G is how a restart finds D1–D5, workspaces, and other circle objects that are linked from the root. Objects that genesis wrote but never linked from G will not be found by that walk.

Fail closed: write the IPFS commits, then move the IOTA ContentHeads. If either name cannot take the link, roll those heads back. A data link does not require that name’s payload-write right.

Newcomers can read a Wendy-link as “a named citation with a version”. Architects should not replace it with a URL field on the object. Implementers should keep the two-phase write.

## Tie-in to Helen and Alice

Alice authors an information object and may attach a Wendy-link. Helen’s circle is discoverable because G is linked to the directories and titles. If Alice’s public key or person DID is stored and never linked from G, a restart walk will not load her, and login will not find the key. That is a Wendy-link duty, not a Godot duty.
