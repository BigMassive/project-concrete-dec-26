---
id: iota
title: IOTA
layer: programme
prerequisites: [distributed-and-decentralised]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
stability: candidate
---

# IOTA

> **Concept Primer.** IOTA is a distributed and decentralised ledger. Nodes that run it keep a shared record. A legitimate update is eventually recognised across the network. Consensus is kept despite failures and hostile actors.

IOTA sits on a [distributed and decentralised](distributed-and-decentralised.html) base. Each full node holds a copy of the ledger. Copies can lag. The algorithms aim at eventual consistency.

A [Circle of Trust](circle-of-trust.html) is one IOTA instance. Many circles are many instances. An embedded circle is another instance, named from the outer one by a DID.

## Names, identity, and tokens

IPFS names change when the bytes change. People still need a lasting name for something that may alter. IOTA can hold an open, non-changing name and a movable IPFS CID. That is the naming path behind a [DID](did.html) and a [ContentHead](content-head.html). Live ground truth already says name-to-head lives on IOTA Identity when that package is configured.

A principal’s truth is a public key. IOTA identity uses that kind of cryptographic key under the hood. Users should not have to handle the raw key day to day. Pseudonyms can give the same person different grants from different bosses without letting those grants be quietly combined.

IOTA can mint unforgeable tokens: notes, vouchers with expiry, tickets. Those tokens can underpin financial-style resource management, and they can carry access grants. December keeps **authority** for the grant one user gives another, and **capability** for the seL4 token. A ledger token is not automatically either of those two things. The translation belongs with the access story.

Unlike a single blockchain, IOTA’s tangle can keep cooperating when part of the network is detached, and later reconcile. That robustness matters in hostile or broken networks.

The ledger itself is open. Confidentiality is a separate matter of keys and grants.

Smart contracts are algorithms in the ledger environment. They can respond to oracles and start other events. Location probability is one sketched use. The oracle rules are still open.

Stock IOTA in the lab harness is a stand-in. Treating that stand-in as the final CONCRETE fabric is out of scope.

## Tie-in to examples

Helen founds a Circle of Trust in [Helen-Alice](helen-alice.html). That founding writes the circle’s names onto one IOTA instance. Alice’s later object moves a ContentHead on that instance.

[Manufacturing](manufacturing.html) already has several organisations, each with its own Circle of Trust. Each circle is its own IOTA instance.
