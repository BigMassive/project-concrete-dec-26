---
id: lean4-kernel
title: Lean 4 kernel track
layer: later
audiences: [formalist, implementer, architect]
prerequisites: [did, capability, content-head]
conformance_tiers: [stub]
lean4_modules: [Concrete.Core]
example_scene: helen-alice
---

# Lean 4 kernel track

> **Concept Primer.** The Lean 4 kernel is the formal twin of the documentation graph. It starts with DID, ContentHead, Principal, Capability, and placeholders for space-time and recorded conflict. Documentation and code move together.

`prototypes/lean4-kernel/Concrete/Core.lean` defines the first structures. Names follow this charter. Conceptual type names remain provisional. The file does not claim that September’s Elixir node has been verified.

## Tie-in to Helen and Alice

Alice’s DID, the ContentHead after her first commit, Alice’s principal key, and the capability that covers or refuses her mutate are the objects the kernel must be able to name.
