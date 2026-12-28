---
id: uncertainty
title: Uncertainty
layer: programme
prerequisites: [maths]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
stability: candidate
---

# Uncertainty

> **Concept Primer.**  No measurement nor model of the world is exact.  To suggest otherwise is foolish.  Uncertainty is everywhere, yet current computer systems often give the illusion of exactness.  Uncertainty needs to become a first class citizen.

All models are wrong but some are useful - George Box

Doubt is not a pleasant condition but certainty is absurd - Voltaire

Uncertainty is a fundamental reality in CONCRETE.  It underpins the concepts of risk and open / closed world assumptions in models and software.

There are many different approaches to recording and calculating uncertainties - many of these will be incompatible with eachother.  Left unchecked, this does, and would cause stovepipes that would prevent interoperability.  CONCRETE therefore needs to provide an abstract common mathematical framework for uncertainty (see quantales).  This approach is itself based on foundational mathematics.

Uncertainty also has important implications for our ontological models of the world.  There is a link here with the concept of possibilia (different possible worlds that fit our data).

This tells us that at a practical level there will be a strong bond between data and associated measures of uncertainty (more data).

## Tie-in to Helen and Alice

In this example, Helen gives Alice authorities to do things within their CONCRETE system.  A CONCRETE system will (see associated notes) have an approach to 'identity'.  This identity system can never be 100% sure of any user's identity (Alice might give her PIN to somebody else).  Authorities therefore include uncertainty metrics (how sure does Helen want the system to be about Alice's identity before it can be used).  If the identity system has already identified Alice with a camera (for instance) and the certainty of that already meets the necessary criteria to use an authority, then there should be no reason for Alice to conduct a separate login task.

## Tie-in to North Sea Drift

One of the main purposes of the North Sea Drift example is to demonstrate the role of uncertainty when dynamically fusing data from different groups.  After the canisters go overboard, Alpha, Beta, Gamma, and Delta hold incomplete radar sweeps, buoy telemetry, weather ensembles, and positioning fixes. A buoy stamp carries a ±50 ms drift bound. Gamma’s clock is given as ±2 ns. If any party dropped those bounds, the fused track would look sharper than the hardware and the sensors allow. Gamma may still help by sharing a wider position bound that keeps the true fix inside it, without exposing classified resolution.
