---
id: authority
title: Authority
layer: authority
prerequisites: [principal]
conformance_tiers: [slice]
lean4_modules: [Concrete.Core]
example_scene: helen-alice
stability: candidate
---

# Authority

> **Concept Primer.** An authority is what one user gives to another user. It is held as data or information, granted for a specific action or resource, and translated into capabilities. Access is checked against the authority. A GraphEdit lock flag is not the access control. Nothing on the critical path proceeds without a covering authority. An authority may also say how sure the system must be of the holder’s identity before that grant can be used.

The meaning of an authority is an ontological reference: a set of information and data objects, each a citation of the commit current when the reference was written. A later reference may name a different set. An earlier one keeps the set it named. An authority may include identity thresholds. The holder may self-restrict.

The identity system can never be 100% sure of any user’s identity. Alice might give her PIN to somebody else. Authorities therefore include uncertainty metrics: how sure the grantor wants the system to be about the holder’s identity before the grant can be used. September vocabulary already says a grant may include identity thresholds, and that identity is never 100% certain. Briefing slides say a grant may be restricted until the system is sure enough that the seated person is that user. December keeps **authority** for that grant. A **capability** remains the seL4 token.

The check is the authority’s identity criteria. If the identity system has already identified Alice, for instance with a camera, and that certainty already meets those criteria, Alice can use the authority without a separate login task. Login is one way to raise the estimate. The grant waits on the estimate, not on a login ceremony of its own.

September’s vocabulary and lab called this grant a capability. That spelling stays a September lab fact. December keeps **capability** for the seL4 token, and uses **authority** for the grant a user gives. The programme site already says that a tool close to seL4 translates tokens into seL4 capabilities. The translation belongs with the rest of the access story.

September’s OTP record still carries holder pubkey, verb, resource, and optional workspace pointer on some paths. The object account treats the authority as an object the walk can reach. Either way, the check is on the node, fail closed. A workspace layout that looks unlocked does not mint verbs. Editing a graph in a way that would widen an authority is denied server-side.

Most user authorities in the Helen and Alice beat point at a workspace CID. Running that workspace is covered by the authority. Discovery is gated in the same spirit. An authority is not an IOTA ControllerCap. The lab wallet that signs Identity updates is not the user’s authority.

The useful questions are which principal holds which verb on which resource, and how sure the node must be that the seated person is that principal. The picture and the authority record stay apart. The check sits on the mutate path, not in the veneer.

September names the identity evidence α / β / ω, matched against those thresholds. This beat uses a login stub that produces numbers which pass Alice’s granted workspaces. That stub is a September lab fact. It is not ML-DSA session binding. The sources do not settle the later evidence set, the combination of scores, or the numeric scale of the uncertainty metric. This note does not invent them.

This draft is for later review. Live `authority` already says an authority may include identity thresholds. The parked `identity` and `uncertainty` drafts are the neighbours for the estimate and the bound. Live notes stay unchanged until the author accepts this draft.

## Tie-in to Helen and Alice

Alice may run a workspace she has been granted. She may not run W1. The denial is the missing covering authority, not a special lock on W1. Helen can run W1 because she holds the bootstrap authority **any**. Godot must show OTP’s refusal, not a local success.

Helen gives Alice authorities to do things within their CONCRETE system. Those grants can carry how sure Helen wants the system to be about Alice’s identity before they can be used. In the current beat the identity check is a login stub that passes Alice’s bundle. A later circle may require a stronger identity estimate before a sensitive authority can be used.

If a camera, or another later source, already identifies Alice well enough for a grant Helen has given her, Alice can use that grant without a separate login task. If the estimate is still below the grant’s criteria, the authority stays unused until the identity evidence is strong enough.
