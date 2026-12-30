---
id: chaos-engineering
title: Chaos engineering
layer: programme
prerequisites: [risk, dynamic-risk-management]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
stability: candidate
---

# Chaos engineering

> **Concept Primer.** It is not enough that a circle could react. People need to do the right thing on the night. Chaos engineering purposefully injects faults into a CONCRETE system so that users and organisations practise failure, recovery, and risk as part of ordinary work.

[Risk](risk.html) and [dynamic risk management](dynamic-risk-management.html) need lived evidence. Disk wipes, shutdowns, communication blocks, and node loss are the kinds of faults a distributed circle will meet. Training on those faults is part of readiness.

The people who impose the failures need an authority higher than the users who will suffer them. That grant is still an authority. It is not a supervisor bypass.

Some systems, for some people, need to be excluded from a given fault. That exclusion is itself useful information about where redundancy is required.

Chaos engineering sits with test and evaluation. It also sits with human practice: estimating risk, and calibrating uncertainty. The technical machinery needs to be in the core, not bolted on after the first outage.

The fault catalogue, the authority path for the injecting team, and the exclusion rules are still open. This note does not invent them.

## Tie-in to examples

[Helen-Alice](helen-alice.html) already tests a refused mutate and a restart that must still match Identity and IPFS. That is a small, labelled failure. A later circle needs practised loss of a node, a link, or a store.

[North Sea Drift](north-sea-drift.html) is already an emergency with incomplete records. Chaos engineering is how parties learn that shape before the gale.
