---
id: helen-alice
title: Helen and Alice
layer: scene
prerequisites: [bootstrap-authority, circle-of-trust, wendy-link, godot-veneer]
conformance_tiers: [slice]
lean4_modules: [Concrete.Core]
example_scene: helen-alice
stability: candidate
---

# Helen and Alice

> **Concept Primer.** Helen and Alice are a running scene. Helen founds a Circle of Trust as King. Alice is admitted, logs in, discovers names, and authors an information object. A principal without a covering authority is refused.

The scene is specified in `docs/examples/helen-alice.md`. This ConceptNote gathers the prerequisites a briefing needs: bootstrap authority, one circle, Wendy-links from G, and a veneer that does not store the head.

The worked questions are stable. May Helen found the circle on a fresh node? May Alice log in after admission? May Alice advance an object she was not granted? After OTP restart, does the plaque still match Identity and IPFS?

September already implemented much of this beat on the lab. Helen and Alice is about the early genesis stages of getting CONCRETE running. Helen and Alice remains the default `example_scene`. A ConceptNote may link to this example and to others when those scenes show the concept.

Continuity with September is intentional. The trees stay separate. December does not edit `sep_26_concrete`. It retells the scene so the documentation approach can be judged on CONCRETE’s own story.

## Tie-in to running examples

Helen and Alice is itself a running example.  Other concepts notes can point to it to highlight an implementation opportunity and/or provide a user with a practical example and/or point the user to a (downstream) live example of that concept in a running system.
