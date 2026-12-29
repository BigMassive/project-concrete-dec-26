---
id: identity
title: Identity
layer: names
prerequisites: [principal]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
stability: candidate
---

# Identity

> **Concept Primer.** Identity is the evidence a circle holds about who is acting. The principal remains the public key. Other sources, starting with a PIN, can support an estimate of whether the seated person is that principal. The estimate is never a claim of perfect certainty. When that estimate already meets the criteria of an authority, a separate login task is unnecessary.

During genesis, the only data that the identity system has are public keys and pins.  Over time, other mechanisms will be added to provide a richer picture.  At this point, the knowledge of the PIN becomes one of potentially many sources of identity which would be used together to form an identity estimate.

If the identity system has already identified Alice, for instance with a camera, and the certainty of that already meets the necessary criteria to use an authority, then there is no reason for Alice to conduct a separate login task. Login remains one identity source. It is one way to raise the estimate. It is not a required extra step once the estimate already covers the grant.

This draft is parked for later review. Live `principal` still says a PIN is a console secret, not the principal. Live `session` and `docs/examples/helen-alice.md` still have Alice log in on the current beat. A draft `distributed-identity` note already covers many later sources. Those neighbours stay unchanged until the author reviews this note.

## Tie-in to Helen and Alice

Helen founds the circle with her public key and a PIN. When she admits Alice, Alice’s public key is the principal, and W1 prints a PIN. Alice later logs in with that console secret. That is the thin genesis picture, and it is still the current beat.

A later circle may add further identity sources, including a camera. If those sources already identify Alice well enough for the authority she needs, she can use that authority without a separate login task. The current beat does not yet show that camera path. How the node then uses Alice’s vault keys without the September login import is still open.
