---
id: ground-truth
title: Ground truth
layer: programme
audiences: [architect, implementer, operator, security, formalist, newcomer]
prerequisites: [concrete]
conformance_tiers: [slice]
lean4_modules: [Concrete.Core]
example_scene: helen-alice
---

# Ground truth

> **Concept Primer.** Ground truth is the authoritative state. For a durable name, that state is the ContentHead on the IOTA Identity document, pointing at an IPFS CID. OTP executes, caches, and checks capabilities. Godot calls OTP HTTP and stores no durable head.

A veneer that keeps its own copy of the head will eventually disagree with the circle. CONCRETE refuses that split. The UI may draw a room, a console, and a plaque. When the plaque needs the current bytes, it asks the node. The node asks Identity for the head and IPFS for the content. If those stores are silent, the UI stays silent.

Three stores hold three kinds of fact. Identity and IPFS are the Circle of Trust. OTP is this node: vault, power, boot stage, endorsement key, and who is logged in. Godot is the room and the console. A lab wallet that signs head updates is a harness key. It is not Helen’s capability.

When Identity is not configured, September kept a lab DID path so a test could run without Docker. New work uses the configured path. December documents that split so a briefing does not treat the leftover lab DID as the product name.

Operators should refresh from the backend after a mutate. Architects should reject any design that lets Godot remember a head across a restart. Implementers should label caches as caches.

## Tie-in to Helen and Alice

When Alice authors an information object, the DID document’s ContentHead moves. If Godot still shows the old plaque after a refresh, the veneer has invented state. The Helen and Alice scene is the daily test of ground truth: create, advance, deny, refresh, and still match Identity and IPFS.
