---
id: data-obfuscation-and-synthetic-data
title: Data obfuscation and synthetic data
layer: objects
prerequisites: [data-object, potential-information-content]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
stability: candidate
---

# Data obfuscation and synthetic data

> **Concept Primer.** Boss-based access asks for the dataset with the least potential information content that can still do the task. Users need algorithms that can strip or obfuscate sensitive data, and algorithms that can produce statistically relevant synthetic data.

Live [Data](data-object.html) is raw material. [Potential information content](potential-information-content.html) is what that material would reveal if turned into information. Two datasets can concern the same subject and still differ sharply in what they would reveal.

Obfuscation reduces what a dataset would reveal while keeping enough for the task. Synthetic data stands in for real records when the real records would reveal too much. Both are tools for the least-data rule. They do not replace a boss grant. A person still cannot self-authorise the raw set.

Metadata can point to alternatives and to tools that reduce what a dataset would reveal. Everyone may add to that guidance.

The assured algorithm library, the quality tests for synthetic sets, and the rule for when a coarsened set is enough are still open. This note does not invent them.

## Tie-in to examples

[North Sea Drift](north-sea-drift.html) already lets Gamma share a wider position bound that still keeps the true fix inside it, without exposing classified sensor resolution. That coarsening is one obfuscation shape.

Alice in [Helen-Alice](helen-alice.html) does not browse D3 as if it were a document. A tool that needed a directory fact should receive the least revealing set that still does the task.
