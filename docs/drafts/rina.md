---
id: rina
title: RINA
layer: later
prerequisites: [circle-of-trust, mesh]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
stability: candidate
---

# RINA

> **Concept Primer.** RINA is the Recursive InterNetwork Architecture: communication as distributed IPC. In CONCRETE it is the programme networking path. The first lab path remains TCP/IP. A TCP harness must be labelled as a harness.

September ADR 0002 put IPFS and IOTA on TCP/IP for the first path. RINA comes later as an overlay. September’s programme map says RINA, not the other networking name used on some briefing slides and on the programme site. December keeps RINA. A Circle of Trust is not a RINA layer. D2 admission of a node endorsement key is a circle fact. Enrolment on a network layer would be a different fact.

Later paper treats recursive network layers as policy-governed communication neighbourhoods, and as a carrier for timing and quality bounds. Those details stay later paper. This note keeps the CONCRETE choice: RINA is the path; TCP/IP is the labelled first lab underlay.

The existing ConceptNote `rina` is the current graph node. This draft keeps RINA and adds the mesh neighbour.

## Tie-in to Helen and Alice

Helen and Alice, on one laptop, do not need RINA to found a circle or to log in. A later second node will need a labelled network path. Until then the beat runs on the lab harness over TCP/IP.
