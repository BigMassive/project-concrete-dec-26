---
id: distributed-security
title: Distributed security
layer: programme
prerequisites: [concrete, distributed-and-decentralised]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
stability: candidate
---

# Distributed security

> **Concept Primer.** CONCRETE’s security model is distributed. There is no single central control that can be the one point of failure. Many mechanisms work together. Each may be compromised. Together they still contribute to the security whole.

This is security in depth on a [distributed and decentralised](distributed-and-decentralised.html) base. Cryptographic keys do much of the work. They are not the whole model. Physical measures, identity evidence, network isolation, and local grants sit beside them.

## Mechanisms that work together

Biometrics and tracking are examples of mechanisms that can work together in this distributed security system. A face, a gait, a fingerprint, a dongle, a carried token, a vehicle, or a location trace can each add evidence. None of them, alone, is the [principal](principal.html). The principal remains the public key. These mechanisms grade confidence that the seated person controls that key, and they can also constrain what may be shown or done in a place.

Other mechanisms sit in the same depth: [trusted hardware](trusted-hardware.html), [seL4](sel4.html) isolation, [authority](authority.html) and [capability](capability.html), information need-to-know, boss grants for data, guards, and physical security of rooms and buildings.

Different teams may run different sensors. Each can publish an output that others use. Who guards those sensors is still open.

## What this note does not settle

The required sensor set, the combination of scores, and the rule that joins a biometric or a track to a grant are still open. This note does not invent them.

## Tie-in to examples

In [Helen-Alice](helen-alice.html), Alice logs in with a console secret. That is one mechanism. A later circle may also use a camera or a track. If those sources already meet the authority’s criteria, a separate login task may be unnecessary. The current beat does not yet show that combination.
