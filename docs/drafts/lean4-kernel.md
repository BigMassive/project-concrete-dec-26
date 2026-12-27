---
id: lean4-kernel
title: Lean 4 kernel track
layer: later
prerequisites: [did, authority, content-head, maths, quantale, scoped-close]
conformance_tiers: [stub]
lean4_modules: [Concrete.Core]
example_scene: helen-alice
stability: candidate
---

# Lean 4 kernel track

> **Concept Primer.** The Lean 4 kernel is the formal twin of the documentation graph. It names the objects a check must be able to talk about, and it is the later place for proofs that a combination, a scoped close, or a mutate kept the declared rules. Documentation and code move together.

December already holds starter structures for DID, ContentHead, principal, and authority, with placeholders for space-time and recorded conflict. Names follow the charter. Conceptual type names remain provisional. The file does not claim that September’s Elixir node has been verified.

Later paper treats Lean 4 as the proof-carrying half of a node: pure combination and declared invariants can be checked, while a live runtime still has to survive faults. September’s lab runtime is Elixir/OTP. The sources do not yet settle how a Lean kernel and that runtime share a check, or which theorems come first.

Later paper also places Lean 4 beside seL4 on one node stack. seL4 was proven with different mathematical tools. That split is an unwanted fracture for now. The CONCRETE sources do not name the tools used for the seL4 proofs, and they do not yet say how a Lean 4 proof and an seL4 proof would be joined. A Lean 4 theorem about Alice’s authority still sits above the kernel proof. It does not replace it.

Maths standards, the combination rule, and scoped close belong in this track because a proof needs a shared meaning of number, fusion, and declared completeness. Graded adoption of that track is left for later. This note is about the standard the kernel would carry.

The existing ConceptNote `lean4-kernel` is the current graph node. This draft deepens it. Prerequisites that name draft notes would become live only after those notes are accepted.

## Tie-in to Helen and Alice

Alice’s DID, the ContentHead after her first commit, Alice’s principal key, and the authority that covers or refuses her mutate are the objects the kernel must be able to name. A later proof that her denied W1 run stayed denied is a kernel duty. The beat itself still runs on the lab node.
