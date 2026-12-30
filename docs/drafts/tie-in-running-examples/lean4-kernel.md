---
id: lean4-kernel
title: Lean 4 kernel track
layer: node-track
prerequisites: [did, authority, content-head]
conformance_tiers: [stub]
lean4_modules: [Concrete.Core]
example_scene: helen-alice
---

# Lean 4 kernel track

> **Concept Primer.** The Lean 4 kernel is the formal twin of the documentation graph. It starts with DID, ContentHead, Principal, Authority, and placeholders for space-time and recorded conflict. Documentation and code move together.

`prototypes/lean4-kernel/Concrete/Core.lean` defines the first structures. Names follow this charter. Conceptual type names remain provisional. The file does not claim that September’s Elixir node has been verified.

## Tie-in to running examples

Alice’s DID, the ContentHead after her first commit, Alice’s principal key, and the authority that covers or refuses her mutate are the objects the kernel must be able to name.
