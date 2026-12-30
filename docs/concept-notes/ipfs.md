---
id: ipfs
title: IPFS
layer: programme
prerequisites: [distributed-and-decentralised, ground-truth]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
stability: candidate
---

# IPFS

> **Concept Primer.** IPFS is content-addressed distributed storage. The name of a block is calculated from its content. The block is immutable. It can be stored and replicated on any node. As long as one connected node has it, it can be recovered.

IPFS sits on a [distributed and decentralised](distributed-and-decentralised.html) base. In a centralised system, a name often reflects a location: a filename, or a web address. That habit is a poor fit for a distributed network. A CONCRETE reader asks for content, not for a disk path on one machine.

Live [Ground truth](ground-truth.html) already says content bytes live on IPFS. The ContentHead on the Identity document points at an IPFS CID. This note is the storage account behind that sentence.

## Content identifiers and IPLD

A CID is a short fingerprint of a block, calculated from the data. A reader can fetch the block, recompute the fingerprint, and check that the bytes are the bytes that were named.

IPLD is the linked-data form of the same idea. Larger structures are named by a new object that contains CIDs of other objects. A satellite image can be tiles, each with its own fingerprint, and a further fingerprint for the list of tiles.

Sensor-style data can be split into separate streams, and those streams chunked into IPLD objects. That split serves security and resource management: a grant or a payment can name a narrower piece. The detailed chunking rules are still open.

## Why immutability matters

A stored block does not change. A new version is a new block with a new CID. People who want a lasting name for “the latest version” need a durable name whose head can move. CONCRETE uses a [DID](did.html) and a [ContentHead](content-head.html) for that lasting name. IOTA Identity holds the head. IPFS holds the bytes.

Immutability also lets users make local replication choices without rewriting someone else’s copy. A block may be copied for long-term use, for risk, for local compute, or for network efficiency. One user’s extra copy does not have to disturb another user.

Stock IPFS in the lab harness is a stand-in. Treating that stand-in as the final CONCRETE fabric is out of scope.

## Tie-in to examples

When Alice authors an information object in [Helen-Alice](helen-alice.html), the first commit lands on IPFS. The ContentHead moves. If she edits the bytes, the DID stays and a new CID becomes current.

[North Sea Drift](north-sea-drift.html) already has radar, buoy, weather, and positioning records that parties may need to keep, replicate, and cite without sharing every secret.
