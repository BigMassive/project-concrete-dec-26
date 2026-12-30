---
id: node
title: Node
layer: names
prerequisites: [concrete]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
stability: candidate
---

# Node

> **Concept Primer.** A node is one computing participant. CONCRETE defines what it means to be a node. The September lab runtime is Elixir/OTP. The product isolation story remains CHERI, seL4, and a PQC TPM, documented with the rest of the node story.

The charter and September vocabulary agree on that split. Briefing slides say everything digital is a node in a decentralised mesh, and that CONCRETE defines the essence of being a node, including policies and services. The consulted papers start from the same physical fact: a mathematical rule is only as trustworthy as the machine that runs it.

A node holds what is the box rather than the circle: vault, power, boot stage, endorsement key, and who is logged in. Circle facts live on Identity and IPFS. Godot draws the node. It does not become the node.

The sources do not yet give a full product definition of node identity beyond the endorsement-key story, or a rule for constrained devices that are not full computers. The programme site itself marks that as unfinished. Node hardware will change. CONCRETE needs to look at both the present machine and the near-future machine.

## Tie-in to Helen and Alice

One laptop is node-1. Helen founds the circle on that node. Alice later logs in on the same node. A second laptop would be another node of the same circle, not a second root.
