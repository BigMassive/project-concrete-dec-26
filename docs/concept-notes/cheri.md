---
id: cheri
title: CHERI
layer: node-track
prerequisites: [capability]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
---

# CHERI

> **Concept Primer.** CHERI attaches bounds and permissions to pointers. In CONCRETE it is part of the product isolation story for a node. September’s lab does not run CHERI. This prototype documents CHERI with the rest of the node story.

A capability in CONCRETE is the seL4 token for a system resource. CHERI is a hardware capability for memory. An authority is the grant one user gives another. These stories rhyme and must not be collapsed. A node that claims it can enforce a scoped close on the machine needs pointer bounds. OTP checks and a labelled lab vault are the September working path. Chip technology will change. The isolation duty stays.

## Tie-in to running examples

Alice’s login must not let a console bug use Helen’s key. On the September lab that is a vault and session rule on the BEAM. CHERI is the machine story for the same separation.
