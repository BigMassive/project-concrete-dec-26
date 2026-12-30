---
id: trilateration
title: Trilateration
layer: node-track
prerequisites: [spacetime-sync, space-time]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
stability: candidate
---

# Trilateration

> **Concept Primer.** Trilateration finds a position from distances. Each distance draws a sphere around a known point. Where the spheres meet is the position. Those distances are almost always measured by time: how long a signal took, multiplied by the speed of the signal. So trilateration and clocks are one subject. A bad clock is a bad position.

People often say triangulation when they mean this. Triangulation uses angles. Trilateration uses distances. CONCRETE’s interest is distances, because radios, sound, and light give times of flight.

## Spheres, then a point

One distance puts you on a sphere around the sender. Two distances put you on the circle where two spheres meet. Three distances can fix a point, or two candidate points, one of which is usually absurd. In the real world the receiver’s clock is also unknown. That unknown is a fourth quantity. A fourth measurement can solve position and clock offset together.

That is why satellite navigation asks for four satellites for a three-dimensional fix. The same habit applies to local beacons: more measurements, and an honest clock bound.

## Why clocks dominate

Light and radio travel about 30 centimetres in one nanosecond. A clock error of a few nanoseconds is already a range error of about a metre. A cheap clock that is out by a millisecond is out by hundreds of kilometres of range. Position error depends on the geometry of the measurements. [Spacetime synchronisation](spacetime-sync.html) matters whenever the distance is taken from a one-way timed signal. Two-way ranging can cancel much of the clock offset. Sound travels far slower than radio, so it tolerates larger clock errors.

A timestamp without a drift bound is incomplete. A position without a clock bound is incomplete. Live spacetime synchronisation already keeps god-view distinct from node belief. Trilateration feeds the belief. It does not become the world’s fact by itself.

## Presence and security

A position from trilateration can feed a [4D manifold presence](4d-manifold-presence.html) tube. It can also be a security signal: this node is not where it claims to be. [Spacetime security](spacetime-security.html) already says clocks and positions need protection. A spoofed signal is a false sphere. Several independent measurements make that spoof harder.

## What this note does not settle

The beacon set, the local radio method, and the product clock standard are still open. This note does not invent them.

## Tie-in to examples

[North Sea Drift](north-sea-drift.html) already fuses positioning fixes with clock bounds. Trilateration is the method behind a fix that came from timed signals. A fused position that dropped those bounds would invent a sharpness the clocks do not have.

[Helen-Alice](helen-alice.html) is one laptop. The beat does not yet show a position from timed distances.
