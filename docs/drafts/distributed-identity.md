---
id: distributed-identity
title: Distributed identity
layer: names
prerequisites: [principal]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
stability: candidate
---

# Distributed identity

> **Concept Primer.** Identity can be supported by many independent sources. Software may form a confidence that the person acting is who they claim to be. An [authority](authority.html) may wait until that confidence is high enough. Login is one source. It is not the only one. When the confidence already meets the authority’s criteria, a separate login task is unnecessary.

The [principal](principal.html) remains the cryptographic person: the index-0 public key. A username is an alias. A PIN is a console secret, not the principal. Distributed identity does not replace that key. It grades the evidence that the seated person controls it.

Sources can include names, secrets, carried tokens, dongles, biometrics, tracking, and other signals. They are situation-dependent. They are not all mandatory. Different teams may run different sensors, each providing outputs that others can use. Biometrics and tracking are examples of those sources. They can also work with other measures in the [distributed security](distributed-security.html) model.

Live [Uncertainty](uncertainty.html) already says an identity system can never be 100% sure. Alice might give her PIN to somebody else. Authorities can therefore include uncertainty metrics: how sure the system must be before the grant can be used.

Keys have to be stored somewhere physical. People lose them. Pseudonyms help limit the damage. Identity services sit with physical security as well as with login. The same evidence can later help building access, screen obscuring, and need-to-know lists. Those joins are still open.

The evidence set, the combination of scores, and the product sensors are still open. This note does not invent them.

## Tie-in to examples

Alice logs in with the console secret after admission in [Helen-Alice](helen-alice.html). That login is a lab identity check. The node must still treat Alice’s public key as the principal.

If a later circle has already identified Alice with a camera, and that confidence already meets the criteria of the authority she needs, Alice can use that authority without a separate login task. The current beat does not yet show that grading.
