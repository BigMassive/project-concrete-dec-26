---
id: data-storage-over-time
title: Data storage over time
layer: programme
prerequisites: [ipfs, ground-truth]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
stability: candidate
---

# Data storage over time

> **Concept Primer.** Live networks are not the only store. Organisations need to keep large amounts of data for a long time. Storage over time has to keep names, commits, and provenance usable after the original node has moved on.

[IPFS](ipfs.html) holds content-addressed blocks. A [DID](did.html) and a [ContentHead](content-head.html) keep a lasting name while the bytes change. Long-term storage has to keep that pair readable: the name, the commit that was current, and the bytes that commit named.

Copies may sit on many nodes. A car node may overwrite local sensor data. A replica elsewhere can keep the block for later use. Pay-to-store choices, garbage collection, and “no data swamps” belong with resource management.

## Compression and Quantale

Long stores grow. Compression is one way to keep them usable. A lawful combination rule matters if compressed or summarised records are later fused with fuller ones. Live [Quantale](quantale.html) is the working name for an ordered combination of evidence and authority. Whether Quantale is the compression rule for storage over time is not settled. This note does not invent that mechanism. A compressed record must not silently become sharper, or more authoritative, than the evidence that remains.

[Physical data movement](physical-data-movement.html) is one way a long store travels when the network is the slower or dearer path.

The media set, the retention rules, and the compression operators are still open.

## Tie-in to examples

Alice’s information object in [Helen-Alice](helen-alice.html) already has a DID and a moving head. A later reader of an old commit needs the bytes that commit named, even if the live head has moved on.

[North Sea Drift](north-sea-drift.html) produces radar, buoy, weather, and positioning records that parties may need after the gale, not only during it.
