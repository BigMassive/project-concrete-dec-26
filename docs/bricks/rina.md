---
id: rina
title: RINA
layer: later
audiences: [architect, implementer, security, formalist]
prerequisites: [circle-of-trust]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
---

# RINA

> **Concept Primer.** RINA is the Recursive InterNetwork Architecture: communication as distributed IPC. In CONCRETE it is the programme networking path. The first lab path remains TCP/IP. A TCP harness must be labelled as a harness.

September’s ADR 0002 put IPFS and IOTA on TCP/IP for the first path. RINA comes later as an overlay. December keeps that triage. A Circle of Trust is not a RINA layer. D2 admission of a node endorsement key is a circle fact. Enrolment on a network layer would be a different fact.

## Tie-in to Helen and Alice

Helen and Alice, on one laptop, do not need RINA to found a circle or to log in. A later second node will need a labelled network path. Until then the beat runs on the lab harness over TCP/IP.
