---
id: content-head
title: ContentHead
layer: objects
audiences: [architect, implementer, formalist, operator]
prerequisites: [info-object, data-object]
conformance_tiers: [slice]
lean4_modules: [Concrete.Core]
example_scene: helen-alice
---

# ContentHead

> **Concept Primer.** ContentHead is the commit CID on the DID document. A mutate names a DID, writes bytes to IPFS, and moves ContentHead. OTP allows the move only when the principal’s capability covers the action.

Name and head are different facts. The DID stays. The head moves when a new commit becomes current. Readers who need “what is this name now?” resolve the DID, read ContentHead, then fetch that CID from IPFS. Readers who need “what was cited then?” use the commit CID stored on a Wendy-link or a citation.

When the Identity package is configured, OTP is not a second ledger for the head. An index-only registry may exist as a cache. After restart, the walk and the Identity document must still agree. September’s later work made iota-only names the rule: if Identity is configured, a lab DID is not a second authority.

A failed head move must fail closed. If a Wendy-link cannot be written on both ends, the heads roll back to the commits that were current. The error names the refused DID.

Formalists can model ContentHead as the mutable field of a named object in `Concrete.Core`. Implementers should submit the Identity update through a typed path, not by scraping a CLI. Operators should treat a stale plaque as a refresh bug until the backend head is checked.

## Tie-in to Helen and Alice

Alice’s first authoring writes a commit and moves ContentHead. If she edits the object, the DID is unchanged and the head advances. Helen can still resolve the same name. A denied mutate leaves the head where it was. Godot, after refresh, must show that unmoved head.
