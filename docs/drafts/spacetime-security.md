---
id: spacetime-security
title: Spacetime security
layer: node-track
prerequisites: [space-time, spacetime-sync]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
stability: candidate
---

# Spacetime security

> **Concept Primer.** Clocks and positions are part of security. Greater accuracy brings greater capability. The reverse is also true: interference with clocks or positions can interfere with people. Spacetime itself needs to be protected.

[Spacetime synchronisation](spacetime-sync.html) is the service that lets nodes share time. This note is the security account of that service, and of the [space-time pieces](space-time.html) that claims are about.

A clock stamps events, orders security records, and feeds navigation. A synchronisation jump can change what a machine does next. A vehicle whose navigation solution jumps may move. Users do not want unknown ghosts in the machine.

A 4D ontology treats timing as part of meaning. Changing the time of an event can change the picture of the world. That timing needs protection, not only measurement.

Ordinary network time and satellite time are not the whole answer. A distributed circle needs a robust synchronisation path that can survive loss of those external references. A ledger can act as a crude clock. It is not a substitute for a proper spacetime service.

Time can also be used to change another party’s capability. Automation and consent matter. A coherent layered security model has to cover that use.

Fibre for time and fibre for data need not be the same path. Physical networking end points may themselves be timed. [DWDM](dwdm.html) is one candidate underlay that can carry both, or that a circle may split when risk requires it. [Technology](technology.html) records that the underlay will change.

The CONCRETE clock standard, the national time tie, and the lab stand-in are still open. The lab uses ordinary machine time on TCP/IP, labelled as lab.

## Tie-in to examples

[Helen-Alice](helen-alice.html) runs on one laptop. The beat does not yet show a clock jump, or a refused act because a timestamp could not be trusted.

[North Sea Drift](north-sea-drift.html) already carries clock bounds. A fused track that dropped those bounds, or that accepted a silent clock jump, would invent a sharpness or a cause the parties cannot see.
