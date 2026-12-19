---
id: cheri
title: CHERI
layer: later
audiences: [security, implementer, architect, formalist]
prerequisites: [capability]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
---

# CHERI

> **Concept Primer.** CHERI attaches bounds and permissions to pointers. In CONCRETE it is part of the product isolation story for a node. September’s lab does not run CHERI. The brick is paper.

A capability in CONCRETE is authority for an action or resource. CHERI is a hardware capability for memory. The two stories rhyme and must not be collapsed. A node that claims it can enforce a scoped close on the machine will eventually need pointer bounds. Until then, OTP checks and a labelled lab vault are the working path.

## Tie-in to Helen and Alice

Alice’s login must not let a console bug use Helen’s key. Today that is a vault and session rule on the BEAM. CHERI is the later machine story for the same separation.
