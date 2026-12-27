---
id: sel4
title: seL4
layer: later
prerequisites: [cheri]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
stability: candidate
---

# seL4

> **Concept Primer.** seL4 is a formally verified microkernel. In CONCRETE it is the intended isolation boundary of a product node. September’s vault is an Elixir process, labelled as a stand-in to be rewritten later.

The kernel isolates subjects and endpoints. A decoder fault should not become authority over another principal’s vault. A capability is the kernel’s unforgeable token: without it, nothing happens. seL4 proofs cover the kernel. They do not, by themselves, prove ContentHead moves or authority coverage. Those remain CONCRETE duties. An authority is later translated into capabilities.

The programme site says seL4’s trustworthiness rests on highly formal mathematical proofs, and that the rest of the stack above seL4 can be developed with the same formal-methods techniques. Later paper places seL4 beside Lean 4 on one node stack. December documentation uses Lean 4 for the kernel track. seL4 was proven with different mathematical tools. That split is an unwanted fracture for now. The CONCRETE sources do not name the tools used for the seL4 proofs, and they do not yet say how those proofs and a Lean 4 proof would be joined.

The existing ConceptNote `sel4` is the current graph node. This draft adds the proof-tool fracture. The live note stays unchanged until this draft is accepted.

## Tie-in to Helen and Alice

Helen and Alice share one laptop in the current beat. Session exit must drop Alice’s use of her vault without killing Helen’s stored grants. seL4 is the later host for that separation. The beat itself still runs on the lab node.
