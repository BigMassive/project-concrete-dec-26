---
id: distributed-identity
title: Distributed identity
layer: node-track
prerequisites: [principal]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
stability: candidate
---

# Distributed identity

> **Concept Primer.** Identity can be supported by many independent sources. Software may form a confidence that the person acting is who they claim to be. An authority may wait until that confidence is high enough. Login is one source. It is not the only one. When the confidence already meets the authority’s criteria, a separate login task is unnecessary.

Briefing slides list names, secrets, carried tokens, biometrics, tracking, and other signals. They say these are situation-dependent, not all mandatory. September vocabulary names α / β / ω as identity evidence against grant thresholds. The Helen and Alice beat uses a login stub that passes granted workspaces. Signed HTTP is part of the identity story.

Principal remains the cryptographic person: the index-0 public key. Distributed identity does not replace that key. It grades the evidence that the seated person controls it.

The sources do not settle the evidence set, the combination of scores, or the product sensors. This note does not invent them.

## Tie-in to Helen and Alice

Alice logs in with the console secret after admission. That login is a lab identity check. The node must still treat Alice’s public key as the principal. A later circle may require stronger evidence before a sensitive authority can be used. The current beat does not yet show that grading.

If a later circle has already identified Alice with a camera, and that confidence already meets the criteria of the authority she needs, Alice can use that authority without a separate login task. Login stays one source among others.
