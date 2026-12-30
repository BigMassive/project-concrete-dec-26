---
id: iota-sel4-translation
title: IOTA to seL4 translation
layer: node-track
prerequisites: [capability, sel4, iota]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
stability: candidate
---

# IOTA to seL4 translation

> **Concept Primer.** Access in CONCRETE has two machine facts that must stay joined. An [IOTA](iota.html) token can carry a grant across a distributed circle. A [seL4](sel4.html) [capability](capability.html) is what the node actually honours. Translation turns the first into the second. Without a capability, nothing happens.

December keeps three words apart. An **authority** is the grant one user gives another. An IOTA token is one way that grant can be minted, moved, and revoked on a ledger. A **capability** is the seL4 token for a resource on a node.

The golden thread runs from the authoriser to the hardware. Translation is the join on that thread. A tool close to seL4 takes the ledger token and produces the kernel capabilities the act needs. A user-facing tool lets people construct and manage the ledger tokens. Nothing on the critical path proceeds without a covering grant, and nothing on the node proceeds without the matching capability.

An IOTA ControllerCap that signs an Identity update is not a seL4 capability, and it is not a user’s authority. [CHERI](cheri.html) pointer bounds are a third hardware story. These must not be collapsed.

Live [Capability](capability.html) already says the translation belongs with the access story, and that the live note does not invent the mechanism. This note names the duty. The exact translation rules, the lifetime of a derived capability, and the revoke path are still open. This note does not invent them.

## Tie-in to examples

When Alice is refused W1 in [Helen-Alice](helen-alice.html), the lab shows a missing grant. In the product story that refusal is also a missing capability. The beat still runs on the lab node. The translation itself is not yet a lab path.
