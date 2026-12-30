---
id: sel4
title: seL4
layer: node-track
prerequisites: [cheri]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
stability: candidate
---

# seL4

> **Concept Primer.** seL4 is a formally verified microkernel. In CONCRETE it is the intended isolation boundary of a product node. September’s vault is an Elixir process, labelled as a stand-in.

The kernel isolates subjects and endpoints. A decoder fault should not become authority over another principal’s vault. A [capability](capability.html) is the kernel’s unforgeable token: without it, nothing happens. seL4 proofs cover the kernel. They do not, by themselves, prove ContentHead moves or authority coverage. Those remain CONCRETE duties. An authority is translated into capabilities. That join is [IOTA to seL4 translation](iota-sel4-translation.html).

## Confused deputy

A confused deputy is a process that holds a capability and can be persuaded to use it for a caller who should not have that power. seL4 is the home of that problem on the node. Isolation of subjects and endpoints is what stops one process from borrowing another’s kernel rights by accident or by trick.

On the circle, [pseudonyms](pseudonym.html) stop a person combining grants from different bosses into a power none of those bosses meant to give. That is the socio- side of the same shape. The kernel side is seL4: a deputy must not use a capability it holds for one subject to serve another subject that was never granted that act.

The exact deputy checks, and the join between a pseudonym and a kernel subject, are still open. This note does not invent them.

## Tie-in to examples

Helen and Alice share one laptop in the current beat. Session exit must drop Alice’s use of her vault without killing Helen’s stored grants. seL4 is the host for that separation. The beat itself still runs on the lab node. If a console helper could use Helen’s key because Alice asked it to, the deputy rule has been broken.
