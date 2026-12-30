---
id: rina
title: RINA
layer: node-track
prerequisites: [circle-of-trust]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
---

# RINA

> **Concept Primer.** RINA is the Recursive InterNetwork Architecture: communication as distributed IPC. In CONCRETE it is the programme networking path. The lab path is TCP/IP. A TCP harness must be labelled as a harness.

September’s ADR 0002 put IPFS and IOTA on TCP/IP for the lab path. RINA is the programme networking path. December keeps both facts: the lab harness may use TCP/IP, and RINA is the CONCRETE path. A Circle of Trust is not a RINA layer. D2 admission of a node endorsement key is a circle fact. Enrolment on a network layer would be a different fact.

## Tie-in to running examples

Helen and Alice, on one laptop, do not need RINA to found a circle or to log in. A second node needs a labelled network path. The beat runs on the lab harness over TCP/IP.
