---
id: quantale
title: Quantale
layer: conceptual
prerequisites: [possibilia, open-world]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
stability: candidate
---

# Quantale

> **Concept Primer.** A Quantale is an ordered combination rule so local judgements can be fused without a central editor. Fusion respects order, stays associative, and does not depend on which party spoke first. **Quantale** is a working name. The combination rule stays.

Quantale is the rule for putting records together. [Uncertainty](uncertainty.md) is the bound that travels with a value. Maths already requires that a recorded uncertainty does not depend on which node ran the calculation. Combination has to carry those bounds. It does not replace them.

The consulted papers treat this as the spine for putting honest local records together: remaining possible histories, error bounds, and four-valued conflict readings can share one kind of lawful combination. Hidden rules fail when a third party arrives: last write wins, the UI is always right, or a supervisor god-view overwrites node belief.

Two parties may combine only where their declared pieces overlap. Agreement on the overlap can join. An empty overlap is a recorded conflict, not a silent average. An echo of one’s own earlier statement must not count as fresh independent evidence. The sources name those duties. They do not yet choose the exact operators, the exact overlap test, or the exact echo check.

September already has pieces of the instinct: authority coverage, citation of a commit, and fail-closed mutates. Combining a bootstrap authority with a narrower grant must not silently upgrade the weaker holder. Authority remains the grant from a boss to a user. Capability remains the seL4 token. The combination rule has to keep those two kinds apart.

The existing ConceptNote `quantale` is the current graph node. This draft deepens it. The working name may change. The live note still depends only on possibilia. This draft also names open-world, which is itself still a draft.

## Tie-in to Helen and Alice

Helen’s **any** authority and Alice’s narrower grant must combine without depending on who logged in last. A restart that reloads authority objects must reach the same coverage as the live node. If the restarted walk and D1 disagree about Alice, the combination rule must keep that conflict visible rather than pick a winner by arrival order.

## Tie-in to North Sea Drift

This is a measurements illustration. Helen and Alice remain the running example. See [North Sea Drift](north-sea-drift.md) and [the scene background](NORTH_SEA_DRIFT.md).

Alpha, Beta, Gamma, and Delta must fuse incomplete radar, buoy, weather, and positioning records. Arrival order is not the combination rule. Agreeing tracks on the overlap can join. A discrepancy on one canister stays visible. Gamma may share a wider bound. The join still has to respect that bound, rather than treat the shared envelope as a sharp local fix.
