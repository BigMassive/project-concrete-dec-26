---
id: coarsening
title: Coarsening
layer: conceptual
prerequisites: [quantale, authority]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
stability: candidate
---

# Coarsening

> **Concept Primer.** A party may share a wider, still truthful statement in place of a sharper local fact. The shared bound still contains the true value. The sharper fact stays local.

The consulted papers use this when a node must help a join without exposing classified resolution. The shared envelope is wider. Because the true fix remains inside that envelope, the shared statement stays true and can still combine with other parties’ views.

This is an authority question as well as a combination question. What a boss allows a user to see, and what a node is willing to publish, are related and not the same. Capability remains the seL4 token. Coarsening is not a capability.

The sources do not settle who may coarsen, how the wider bound is declared, or how a later reader knows that coarsening happened. This note names the idea only.

## Tie-in to Helen and Alice

Alice may be allowed to know that an object exists, or to run a workspace, without being given a sharper payload the circle holds for Helen. A briefing that treats every successful discovery as a full read has skipped this distinction. The lab beat does not yet implement a coarsening rule.
