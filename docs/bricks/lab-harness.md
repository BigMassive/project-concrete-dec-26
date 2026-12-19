---
id: lab-harness
title: Lab harness
layer: programme
audiences: [implementer, architect, operator, newcomer]
prerequisites: [ground-truth]
conformance_tiers: [slice]
lean4_modules: []
example_scene: helen-alice
---

# Lab harness

> **Concept Primer.** The lab harness is the disposable Docker Compose topology that gives a prototype private IPFS and a local IOTA network. It is not the product node architecture. If a briefing mentions the harness, it must say so.

September’s blank test starts clean and ends wiped. `session-up` starts IPFS and IOTA, publishes a new Identity package, and leaves OTP running. `session-down` stops the stack and wipes again. A named lab checkpoint continues one circle. It is a harness copy, not a second ledger.

The harness may use a privileged lab supervisor for god-view: powered, boot stage, zeroised. That supervisor never holds the bootstrap capability. Product narrative remains equal peers. Four containers per node, vendored ledger trees, and a supervisor as mesh authority are residues December should not re-import as architecture.

Required tools stay open source. Godot runs on the host. Stock IPFS and stock IOTA are stand-ins. Treating them as the final CONCRETE fabric is out of scope.

December’s documentation site is not the lab harness. It briefs readers. It does not publish Identity packages or wipe `lab/data/`. September remains the tree that runs the lab until a later decision moves that work.

## Tie-in to Helen and Alice

Helen’s genesis needs a fresh instance: new chain id, new Identity package, empty circle. That freshness is a harness duty. Alice’s later login continues the same circle only if the harness was not wiped. A briefing that confuses those two starts will send an operator to the wrong command.
