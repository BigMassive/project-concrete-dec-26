---
id: authority
title: Authority
layer: authority
prerequisites: [principal]
conformance_tiers: [slice]
lean4_modules: [Concrete.Core]
example_scene: helen-alice
---

# Authority

> **Concept Primer.** An authority is what one user gives to another user. It is held as data or information, granted for a specific action or resource, and translated into capabilities. Access is checked against the authority. A GraphEdit lock flag is not the access control. Nothing on the critical path proceeds without a covering authority.

The meaning of an authority is an ontological reference: a set of information and data objects, each a citation of the commit current when the reference was written. A later reference may name a different set. An earlier one keeps the set it named. An authority may include identity thresholds. The holder may self-restrict.

September’s vocabulary and lab called this grant a capability. That spelling stays a September lab fact. December keeps **capability** for the seL4 token, and uses **authority** for the grant a user gives. The programme site already says that a tool close to seL4 translates tokens into seL4 capabilities. The translation belongs with the rest of the access story.

September’s OTP record still carries holder pubkey, verb, resource, and optional workspace pointer on some paths. The object account treats the authority as an object the walk can reach. Either way, the check is on the node, fail closed. A workspace layout that looks unlocked does not mint verbs. Editing a graph in a way that would widen an authority is denied server-side.

Most user authorities in the Helen and Alice beat point at a workspace CID. Running that workspace is covered by the authority. Discovery is gated in the same spirit. An authority is not an IOTA ControllerCap. The lab wallet that signs Identity updates is not the user’s authority.

The useful questions are which principal holds which verb on which resource. The picture and the authority record stay apart. The check sits on the mutate path, not in the veneer.

## Tie-in to running examples

Alice may run a workspace she has been granted. She may not run W1. The denial is the missing covering authority, not a special lock on W1. Helen can run W1 because she holds the bootstrap authority **any**. Godot must show OTP’s refusal, not a local success.
