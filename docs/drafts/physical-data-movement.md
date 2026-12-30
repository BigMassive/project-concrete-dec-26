---
id: physical-data-movement
title: Physical data movement
layer: programme
prerequisites: [data-storage-over-time]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
stability: candidate
---

# Physical data movement

> **Concept Primer.** Packet networks are not the only way to move data. Storage media can be carried. For large volumes, that path can be quicker and cheaper than a fibre transfer. Physical data movement is part of the foundation’s data story.

[RINA](rina.html) is the programme networking path. It does not retire carried media. [Data storage over time](data-storage-over-time.html) often produces volumes that a contested or thin link cannot move in useful time.

A carried store still needs durable names, commits, and a covering grant. Moving a disk does not mint an authority. It does not make the bytes public. Provenance has to survive the journey: where the media came from, which commits it holds, and who was allowed to receive it.

One-way paths exist beside carried media. Those paths have their own risks. They are not a substitute for naming and grants.

The media types, the chain of custody, and the join to a Circle of Trust after the media arrives are still open. This note does not invent them.

## Tie-in to examples

[North Sea Drift](north-sea-drift.html) may need a bulk radar or weather store moved to a party whose link is down. The names and bounds still have to travel with the bytes.

[Manufacturing](manufacturing.html) already has geographically dispersed organisations. A large design or stock dataset may move by carried media when the network cannot.
