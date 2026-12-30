---
id: trusted-hardware
title: Trusted hardware
layer: node-track
prerequisites: [sel4]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
stability: candidate
---

# Trusted hardware

> **Concept Primer.** Hardware can never be fully trusted. Trust is not a binary trusted or untrusted fact. It is a risk. A node needs a working account of whether the hardware is what it claims to be, whether it has been tampered with, and whether it does what is expected.

The product isolation story for a node is [CHERI](cheri.html), [seL4](sel4.html), and a PQC TPM. This note is the wider hardware-risk account around that story. It covers chips, and also the other hardware a node depends on.

## Questions a node has to keep asking

Is it what I think it is?

Has it been tampered with?

Even if it is what I think it is, does it do what I expect it does?

Does the hardware work in a deterministic way, so that [seL4](sel4.html) and the rest of the node can reason about it?

Design and supply chain matter. A sovereign chip facility is not the whole answer. The properties and organisational principles of such facilities matter. Density and in-silica sophistication are not the same as trust. Some sophisticated techniques can work against determinism. Huge foundries are also attractive targets.

There may be work that belongs in silica and is not there yet, including networking, resource management, and supervision. That remains open.

## Tamper, monitoring, and later use

Chips can be designed with trust in mind: harder to de-cap without people noticing, and able to poll that something is still turned on. On-chip software can help monitor factors that change the perceived risk of a piece of hardware. CONCRETE nodes can help monitor other CONCRETE nodes, so that modification is harder to hide. Physical security sits with that monitoring.

Hand-me-down hardware follows from risk management. If a processor’s provenance becomes too unknown for one use, it need not be scrapped. It may still be fit for another use.

## What this note does not settle

The detailed FPGA story is still open. [Photonics and chips](photonics-and-chips.html) names the FPGA as a reconfigurable chip. [Technology](technology.html) records that the hardware set will change. The exact TPM enrolment path, the supply-chain checks, and the hand-me-down thresholds are still open. This note does not invent them.

September’s lab does not run CHERI, seL4, or a PQC TPM. The lab vault is a labelled stand-in.

## Tie-in to examples

[Helen-Alice](helen-alice.html) shares one laptop in the current beat. That beat does not yet show a node judging whether its hardware is the hardware it thinks it is.

[North Sea Drift](north-sea-drift.html) already depends on clocks and sensors with stated bounds. A fused track that treated unknown hardware as perfect would invent a sharpness the machines do not have.
