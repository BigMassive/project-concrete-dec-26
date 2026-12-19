---
id: helen-alice
title: Helen and Alice
layer: scene
audiences: [newcomer, operator, architect, implementer, security, formalist]
prerequisites: [bootstrap-capability, circle-of-trust, wendy-link, godot-veneer]
conformance_tiers: [slice]
lean4_modules: [Concrete.Core]
example_scene: helen-alice
---

# Helen and Alice

> **Concept Primer.** Helen and Alice are the running scene. Helen founds a Circle of Trust as King. Alice is admitted, logs in, discovers names, and authors an information object. A principal without a covering capability is refused.

The scene is specified in `RUNNING_EXAMPLE.md`. This brick gathers the prerequisites a briefing needs: bootstrap authority, one circle, Wendy-links from G, and a veneer that does not store the head.

The worked questions are stable. May Helen found the circle on a fresh node? May Alice log in after admission? May Alice advance an object she was not granted? After OTP restart, does the plaque still match Identity and IPFS?

September already implemented much of this beat on the lab. December documents it as the acceptance scene for the stronger corpus. A brick that cannot be tied to Helen or Alice is not ready for this graph.

Continuity with September is intentional. The trees stay separate. December does not edit `sep_26_concrete`. It retells the scene so the documentation approach can be judged on CONCRETE’s own story.

## Tie-in to Helen and Alice

The tie-in is the scene itself. Genesis, admission, login, authoring, denial, and refresh are the beats. Every other brick in this repository should be able to point at one of those beats without changing the programme’s words.
