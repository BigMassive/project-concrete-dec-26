---
id: capability
title: Capability
layer: authority
audiences: [security, architect, implementer, operator, formalist, newcomer]
prerequisites: [principal]
conformance_tiers: [slice]
lean4_modules: [Concrete.Core]
example_scene: helen-alice
---

# Capability

> **Concept Primer.** A capability is authority, held as data or information, granted for a specific action or resource. Access is cap-checked. A GraphEdit lock flag is not the access control. Nothing on the critical path proceeds without a covering capability.

The meaning of a capability is an ontological reference: a set of information and data objects, each a citation of the commit current when the reference was written. A later reference may name a different set. An earlier one keeps the set it named. A capability may include identity thresholds. The holder may self-restrict.

September’s OTP record still carries holder pubkey, verb, resource, and optional workspace pointer on some paths. The later account treats the capability as an object the walk can reach. Either way, the check is on the node, fail closed. A workspace layout that looks unlocked does not mint verbs. Editing a graph in a way that would widen authority is denied server-side.

Most user capabilities in the Helen and Alice beat point at a workspace CID. Running that workspace is the capability. Discovery is cap-gated in the same spirit. A capability is not an IOTA ControllerCap. The lab wallet that signs Identity updates is not the user’s capability.

Security readers should ask which principal holds which verb on which resource. Architects should keep the picture and the authority record apart. Implementers should put the check on the mutate path, not in the veneer.

## Tie-in to Helen and Alice

Alice may run a workspace she has been granted. She may not run W1. The denial is the missing covering capability, not a special lock on W1. Helen can run W1 because she holds **any**. Godot must show OTP’s refusal, not a local success.
