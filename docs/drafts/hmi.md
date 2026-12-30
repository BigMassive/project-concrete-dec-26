---
id: hmi
title: HMI
layer: programme
prerequisites: [stovepipes]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
stability: candidate
---

# HMI

> **Concept Primer.** HMI is the human-machine interface. Current digital [stovepipes](stovepipes.html) each have their own interface habits. When those technical barriers fall, people need a coherent approach. Users do not want every new tool to invent its own way of working.

Coherence is not a single forced interface. Different people respond to different interfaces. The aim is coherence among families of interface components, so that a person can carry a working account from one tool to the next.

Risk views need that coherence. If every tool draws risk in its own way, a person cannot make an apples-to-apples comparison, and the mental workload rises. The same is true across many other domains.

A coherent HMI is part of understandability and predictability. A simple-looking screen is not enough if the tool behind it behaves unlike every other tool the person already knows.

The [Godot veneer](godot-veneer.html) is the lab’s thin physical-world view. It is not the HMI standard. December’s documentation site is a reader, not that standard either.

The detailed HMI design language, and the best practices for people who set systems up, are still open. This note does not invent them.

## Tie-in to examples

[Helen-Alice](helen-alice.html) uses one console for genesis, login, and authoring. A new user can follow that beat. The beat does not yet show a family of tools sharing one HMI language.

[Manufacturing](manufacturing.html) already asks that a new user grasp the essentials in a few minutes. A pile of unrelated interfaces would defeat that test.
