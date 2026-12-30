---
id: hardware-identity
title: Hardware identity
layer: node-track
prerequisites: [trusted-hardware, rina]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
stability: candidate
---

# Hardware identity

> **Concept Primer.** A node’s hardware needs a durable identity. Access control, networking, and trust all need to name the machine, not only the person. Hardware identity is that name, and the account of whether this box is the box it claims to be.

[Trusted hardware](trusted-hardware.html) asks whether the machine is what it claims, whether it has been tampered with, and whether it does what is expected. Hardware identity is the naming side of that question.

[RINA](rina.html) needs named endpoints. A process, and the hardware it runs on, should be identifiable so that a grant can follow a golden thread to the machine. D2 already holds node endorsement keys for a [Circle of Trust](circle-of-trust.html). That is a circle admission fact. Hardware identity is the wider duty: this processor, this TPM, this peripheral, this provenance.

A raw processor is rarely useful without peripherals. Those peripherals also need a place in the identity story. Constrained devices that are not full computers are still open.

Supply chain, tamper evidence, and hand-me-down use all depend on knowing which hardware this is. If identity is lost or forged, later risk judgements have nothing firm to stand on.

The product encoding of hardware identity, beyond the endorsement-key story, is still open. This note does not invent it. The hardware that must be named will change over time.

## Tie-in to examples

In [Helen-Alice](helen-alice.html), node-1 is the laptop. Genesis writes that node’s endorsement key into D2. The beat does not yet show a second box proving it is the hardware it claims to be before it joins.
