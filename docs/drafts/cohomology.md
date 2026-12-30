---
id: cohomology
title: Cohomology
layer: conceptual
prerequisites: [space-time, recorded-conflict]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
stability: candidate
---

# Cohomology

> **Concept Primer.** Cohomology, in CONCRETE, is a candidate way to measure whether local pictures can be glued into one global picture. If the pieces truly agree on every overlap, they join. If each pair matches only after an offset, and those offsets do not cancel round a loop, gluing fails. That failure is an obstruction. **Cohomology** is a working name for that obstruction test. Whether this spelling is adopted is still open.

## Local pieces and overlaps

Suppose three cameras watch a ring of rooms. Each camera’s record is locally honest. On the stretch where two cameras overlap, the two records should describe the same person, at the same time, in the same place. If they truly agree, the records can be glued into one story of the ring.

Sometimes each pair can be made to match only after an offset, and the whole still fails. Camera A is one second ahead of B, B is one second ahead of C, and C is one second ahead of A. Each handshake looks locally tidy. Round the ring, the offsets do not cancel. There is no single clock story. That leftover loop is the obstruction.

## What cohomology measures

Cohomology keeps count of those leftovers. If the obstruction vanishes, gluing can succeed. If the obstruction does not vanish, no amount of local patching will make one global presence path. The honest act is to record the conflict, not to invent a tidy global story. The obstruction does not, by itself, say which camera lied.

[Recorded conflict](recorded-conflict.html) already stores disagreement. Cohomology is one candidate way to detect a disagreement that only appears when several overlaps are taken together.

## Link to presence

[4D manifold presence](4d-manifold-presence.html) talks of tubes, intersections, and gluing. Cohomology is the check on that gluing. [Nullifier](nullifier.html) is the act of retracting a presence hypothesis that the obstruction has made impossible.

## What this note does not settle

The CONCRETE encoding of an obstruction, and whether cohomology is the public spelling, are still open. The idea that local presence pictures must be checkable for gluing is the claim. This note does not invent the algebra.

## Tie-in to examples

[North Sea Drift](north-sea-drift.html) already keeps a conflict on canister 12 while letting agreeing tracks join. A presence obstruction is the same habit: keep the disagreement, do not force a false global picture.

[Helen-Alice](helen-alice.html) is one laptop. The beat does not yet glue several local presence pictures.
