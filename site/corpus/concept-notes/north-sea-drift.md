---
id: north-sea-drift
title: North Sea Drift
layer: scene
prerequisites: [running-examples, circle-of-trust]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
stability: candidate
---

# North Sea Drift

> **Concept Primer.** North Sea Drift is a named running example.  Four parties fuse incomplete radar, buoy, weather, and positioning records after canisters fall overboard. It helps to highlight how multiple disparate organisations can use CONCRETE to deal with a dynamic situation that would otherwise not be feasible.

North Sea Drift allows us to explore many parts of CONCRETE including: dynamically combining measurement uncertainties, the combined use of 4D and quantum ontologies, and sharing data without sharing secrets.  It provides us with a backdrop to explore how disparate organisations might cooperate in the future.

## Example background

Four different organisations have never integrated their systems. They must cooperate in an emergency. Each organisation has its own CONCRETE system (four parties, four Circles of Trust).

- **Node Alpha.** A commercial cargo fleet vessel, MV Borealis.
- **Node Beta.** A shore oceanographic centre. It operates coastal radar, drifting buoys, and ocean models.
- **Node Gamma.** A research vessel, RV Heisenberg. It carries a chip-scale atomic clock and classified sensor resolution.
- **Node Delta.** A search-and-rescue drone swarm coordinator.

At 09:40 UTC in a North Sea gale, a sealed container of 12 hazardous canisters breaks loose aboard Borealis and falls overboard. Between 09:45 and 11:30 UTC the four nodes must fuse incomplete radar sweeps, drifting buoy telemetry, probabilistic weather ensembles, and positioning fixes to locate the canisters.

### Original demonstration concepts

(This example can be used for many things, but here are some of the original uses)

This was used to highlight how clock drift can be managed, how to deal with and benefit from sensor contradictions, the need for CONCRETE to deal with feedback loops (when system A feeds B feeds C, but C feeds A - this has to be dealt with), and Gamma’s need to help without exposing classified sensor resolution.

A drifting buoy stamps wave telemetry with its local time and a ±50 ms drift bound. Gamma’s clock is given as ±2 ns. A fused position without those bounds would invent a sharpness the hardware does not have.

Agreeing canister tracks may join. A discrepancy on one canister, numbered 12, is kept as a conflict on that overlap. The rest of the join can still stand.

To hide classified sensor sharpness, Gamma may share a wider position bound that still keeps the true fix inside it. That coarsening is a local ±0.05 m accuracy widened to a shared ±25.0 m envelope. Live [Uncertainty](uncertainty.html) already uses the wider-bound reading, without those two figures.

#### Worked questions

May a fused track drop the buoy’s ±50 ms bound, or Gamma’s ±2 ns clock bound?

May Gamma share a wider envelope that still contains the true fix, without exposing classified resolution?

If the records disagree on canister 12, may the agreeing tracks still join, with that conflict kept?

## Tie-in to running examples

North Sea Drift is itself a running example.  Other concepts notes can point to it to highlight an implementation opportunity and/or provide a user with a practical example and/or point the user to a (downstream) live example of that concept in a running system.
