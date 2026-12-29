---
id: scoped-close
title: Scoped close
layer: conceptual
prerequisites: [authority, space-time, open-world]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
stability: candidate
---

# Scoped close

> **Concept Primer.** A claim may be treated as settled only inside a declared scope: a set of parties, a space-time piece, and an authority. Outside that scope the claim stays open. **Scoped close** is a working name. The consulted papers also call this a locally closed world inside an open universe.

The world stays open by default. Missing evidence stays unknown. Operations still need decisions. Helen must be able to found the circle. Alice must be able to author an object she was granted. A scoped close is the declared exception: who may rely on the settlement, over which piece, under which authority, and for which predicates the local window treats as complete.

September already scopes authority: an authority covers a verb and a resource; **any** is the exception that covers everything on a fresh instance. September’s lab called that grant a capability. December keeps authority for the grant from a boss to a user, and capability for the seL4 token. A login session settles “Alice is seated” for this node and this interval. It does not settle Alice’s rights on another node.

The consulted papers add that two scoped closes may be joined only where their pieces overlap, and that a solver may later check whether any remaining history still fits that overlap. The sources do not yet settle the solver, the wire format, or the exact declaration record. This note does not invent them.

The existing ConceptNote `scoped-close` is the current graph node. This draft deepens it and adds the open-world neighbour.

## Tie-in to Helen and Alice

Alice logged in is a scoped fact of this console session. Exit session ends that scope. Helen’s vault use must not linger. An authority denial is a scoped refusal: this principal, this mutate, this moment. Godot showing a local success would be an unscoped lie. A restart that cannot find Alice leaves an open question outside any close that claimed the walk was complete.
