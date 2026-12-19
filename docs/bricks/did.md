---
id: did
title: DID
layer: names
audiences: [newcomer, architect, implementer, formalist, operator, security]
prerequisites: [ground-truth]
conformance_tiers: [slice]
lean4_modules: [Concrete.Core]
example_scene: helen-alice
---

# DID

> **Concept Primer.** A DID is a durable name. In this prototype a name on an instance is `did:iota:<chain id>:<identity object id>`. The chain id comes from that genesis. IINL is a Mar_26 residue and is not the naming path.

A filename is not a durable name. A database row id is not a durable name. CONCRETE needs a name that can move its head, be cited at a past commit, and be recognised on one Circle of Trust. The DID is that name. The DID document holds the ContentHead. The head points at the current commit CID on IPFS.

The instance itself is a DID when it needs a name beyond the chain id. Another Circle of Trust is another instance, named from the outer one by a DID. Several roots on one chain are not several circles.

Phase 1 September used `did:concrete:lab:…` while Identity was unconfigured. That leftover remains a lab method. Configured work uses `did:iota:…`. December briefings should say which path a sentence is about.

Formalists can treat the DID as the stable identifier in `Concrete.Core`. Implementers should never mint a second durable name for the same object “for the UI”. Operators discover DIDs; they do not rename them by editing a plaque.

## Tie-in to Helen and Alice

G is a DID. Alice’s new information object is a DID. D3 names people with DIDs. When Alice discovers names after login, she is walking durable names, not a local Godot list. If a Wendy-link cites Alice’s object, it cites that DID and the commit CID current when the link was written.
