---
id: capability
title: Capability
layer: authority
prerequisites: [authority]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
---

# Capability

> **Concept Primer.** A capability is the seL4 token: a unique unforgeable permission to access or use a specific resource in the system. Without a capability, nothing happens. An authority that a user gives to another user is translated into capabilities.

The programme site states the seL4 sense. A capability bestows fine-grained access to sub-components, processes, networking, memory, disks, and other resources of the node. CONCRETE’s access-control story is based on that kernel model. The golden thread runs from the authoriser to the hardware.

December therefore keeps two words apart. An **authority** is the grant one user gives another. A **capability** is the seL4 token that the machine actually honours. September’s lab checked holder, verb, and resource, and called that record a capability. That is a September lab fact. The translation from authority into seL4 capabilities belongs with the rest of the access story. This note does not invent that mechanism.

CHERI capabilities are hardware pointer bounds. They rhyme with seL4 capabilities and must not be collapsed into a user grant. An IOTA ControllerCap signs an Identity update. It is not a seL4 capability, and it is not a user’s authority.

## Tie-in to running examples

When Alice is refused W1, the lab shows a missing grant. In the product story that refusal is also a missing capability: the node has nothing unforgeable that lets her run W1. Helen’s bootstrap authority is the special grant that can cover such a capability. The beat itself still runs on the lab node.
