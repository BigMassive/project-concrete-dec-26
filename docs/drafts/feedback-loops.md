---
id: feedback-loops
title: Feedback loops
layer: conceptual
prerequisites: [quantale]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
stability: candidate
---

# Feedback loops

> **Concept Primer.** A feedback loop is a cycle of reports: system A feeds B, B feeds C, and C feeds A. An echo of one’s own earlier statement must not count as fresh independent evidence. **Feedback loops** is the working name.

Fusion needs a public combination rule. A loop breaks that rule if the same observation walks around the parties and comes back looking new. Confidence then inflates. A fused track looks sharper than the sensors allow.

CONCRETE has to deal with that cycle. Arrival order is not the combination rule. An echo is not a second measurement. Provenance, valid time, and processing time are related duties: a later reader needs to know whether a record is a new observation or a return of an earlier one.

This draft names the duty. It does not settle the echo check, the provenance mark, or the loop test. Those remain open until the author returns to this note.

## Tie-in to running examples

Helen and Alice can show a simpler echo: a restart that reloads authority objects must reach the same coverage as the live node, not a coverage that grew because the same grant was read twice. North Sea Drift is the stronger case. Alpha, Beta, Gamma, and Delta fuse incomplete records. If one party’s track is passed on and later returns as if it were a new radar sweep, the join has treated a loop as fresh evidence.
