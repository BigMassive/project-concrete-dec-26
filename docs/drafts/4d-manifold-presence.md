---
id: 4d-manifold-presence
title: 4D manifold presence
layer: conceptual
prerequisites: [space-time, distributed-identity]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
stability: candidate
---

# 4D manifold presence

> **Concept Primer.** Presence is not a single dot on a map. A person or a node traces a path through space and time. **4D manifold presence** is the working name for treating that path as a tube: a region of space over an interval of time. Tubes can intersect. Local pictures can be glued. Cameras and other physical sensors can feed those tubes.

A login says “someone used this key at this console.” Presence asks a wider question: where was this person, over what interval, and does that path fit the other evidence?

## Tubes

A tube is a path with thickness. The thickness is uncertainty. A person is not a mathematical point. A camera sees a region. A clock has a bound. A track has gaps. The tube holds all of that: this body, in this volume, during this interval, with these bounds.

[Space-time piece](space-time.html) already says a claim names a region and an interval. A presence tube is that habit applied to a person or a node over time.

## Intersections

Two tubes intersect when they claim overlapping space and overlapping time. Alice’s tube and a laptop’s tube may intersect at a console. Two people cannot honestly occupy the same small volume at the same time. An intersection can support a claim (“Alice was at this node”) or raise a conflict (“two bodies, one seat”).

[Trilateration](trilateration.html) can feed a tube with a position. A camera can feed a tube with a sighting. Neither, alone, is identity. Together they grade presence.

## Gluing

Each room, camera, or node may hold a local picture. Gluing asks whether those local pictures can become one coherent path. If the pieces truly agree on the overlaps, the tubes join. If they match only after offsets that do not cancel, the disagreement is kept. [Cohomology](cohomology.html) is the mathematical name for measuring when local pieces fail to glue. [Recorded conflict](recorded-conflict.html) is the CONCRETE habit of storing that disagreement.

Gluing should stay local where it can. Sharing every camera frame with every node would not scale, and would itself be invasive. Neighbours compare overlaps. The circle does not need one central cinema of everyone’s day.

## Cameras, physical security, and identity

A camera is a presence sensor. It can support [physical security](physical-security.html): is this rack still attended, did someone enter this room, is a screen being watched by the wrong person. It can also support [distributed identity](distributed-identity.html): the seated person looks like the claimed principal.

A camera is not the principal. The principal remains the public key. The camera grades confidence that the seated person controls that key, and that the body in the room is the body the grant assumed. [Alpha, beta, omega](alpha-beta-omega.html) are the grades. A camera reading has likelihood, confidence, and weight.

Cameras also create insider risk. An [auditor](auditor.html) may need presence records. Those records are sensitive. Need-to-know still applies.

## What this note does not settle

The tube encoding, the camera rules, the locality of sharing, and the join from a tube to a grant are still open. This note names the idea. It does not invent the sensor plan.

## Tie-in to examples

[Helen-Alice](helen-alice.html) already cares who is seated. The beat does not yet draw a presence tube, or glue a camera sighting to a login.

[North Sea Drift](north-sea-drift.html) already fuses tracks with clock bounds. Presence tubes are the same 4D habit applied to people and nodes in a room or a base.
