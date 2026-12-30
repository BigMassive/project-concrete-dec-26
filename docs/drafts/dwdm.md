---
id: dwdm
title: DWDM
layer: node-track
prerequisites: [rina, spacetime-sync]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
stability: candidate
---

# DWDM

> **Concept Primer.** DWDM is Dense Wavelength Division Multiplexing: many independent light channels on one fibre, each on its own wavelength. In CONCRETE it is a candidate physical underlay for [RINA](rina.html) and for [spacetime synchronisation](spacetime-sync.html). [Photonics and chips](photonics-and-chips.html) is the wider light-and-chip account. [Technology](technology.html) already says the underlay will change.

One fibre is a strand of glass. Light can travel down it. DWDM sends many such light streams at once, each on a slightly different colour, tightly packed. A multiplexer combines the colours. A demultiplexer separates them at the far end. Each channel is its own conversation, not a share of one mixed signal.

“Dense” means the colours sit close together, so one fibre can carry many channels. That is how existing glass can carry far more traffic without laying a new cable for every stream.

## Why CONCRETE cares

[RINA](rina.html) is the programme networking path. A network still needs a physical plant. DWDM is one candidate plant: high capacity, many channels, one fibre.

[Spacetime synchronisation](spacetime-sync.html) is first-class. Clocks need a path that can carry time as well as data. A candidate design puts DWDM on the same physical fibre for RINA and clock sync. [Spacetime security](spacetime-security.html) already says fibre for time and fibre for data need not be the same path. Those two sentences can sit together: DWDM can carry both, and a circle may still choose separate paths when risk or engineering requires it.

Physical networking endpoints may themselves be timed. A DWDM terminal is such an endpoint. Its identity, tamper story, and clock belong with [hardware identity](hardware-identity.html) and trusted hardware.

## What DWDM is not

DWDM is not RINA. RINA is the networking architecture. DWDM is a way of using fibre under that architecture, or under another.

DWDM is not the lab path. The lab currently uses TCP/IP, labelled as harness. Building a DWDM plant is not a lab deliverable of the current prototype.

DWDM is not a promise that every CONCRETE deployment must own national fibre. A circle may use a provided underlay. The foundation still needs to say how networking and time sit on that underlay.

## What this note does not settle

The channel plan, the join of time and data on one fibre, the lab stand-in, and the rule for a circle that has no DWDM plant are still open. This note does not invent them.

## Tie-in to running examples

[Helen and Alice](helen-alice.html) is one laptop. The beat does not need DWDM to found a circle.

[North Sea Drift](north-sea-drift.html) already has parties that must cooperate when links are incomplete. A later telling can add the physical underlay: which fibre carried the records, and which path carried the clocks.
