---
id: sel4
title: seL4
layer: later
prerequisites: [cheri]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
---

# seL4

> **Concept Primer.** seL4 is a formally verified microkernel. In CONCRETE it is the intended isolation boundary of a product node. September’s vault is an Elixir process, labelled as a stand-in to be rewritten later.

The kernel isolates subjects and endpoints. A decoder fault should not become authority over another principal’s vault. A capability is the kernel’s unforgeable token: without it, nothing happens. seL4 proofs cover the kernel. They do not, by themselves, prove ContentHead moves or authority coverage. Those remain CONCRETE duties. An authority is later translated into capabilities.

## Tie-in to Helen and Alice

Helen and Alice share one laptop in the current beat. Session exit must drop Alice’s use of her vault without killing Helen’s stored grants. seL4 is the later host for that separation. The beat itself still runs on the lab node.
