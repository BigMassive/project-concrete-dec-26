---
id: quantale
title: Quantale
layer: conceptual
audiences: [architect, formalist, implementer]
prerequisites: [possibilia]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
---

# Quantale

> **Concept Primer.** A Quantale is an ordered algebra for combining evidence and authority. Fusion is associative, respects order, and does not depend on which party spoke first. **Quantale** is a working name for that combination rule.

CONCRETE needs a public rule for putting two honest records together. Hidden rules — last write wins, the UI is always right, the supervisor’s god-view overwrites node belief — fail when a third party arrives. An ordered combination rule keeps local judgements composable. Stronger evidence stays stronger. Combining a bootstrap grant with a watch-only grant does not silently upgrade the weaker holder.

September already has pieces of this instinct: capability coverage, citation of a commit, and fail-closed mutates. The Quantale brick is the December place to say that combination itself must be lawful, not only the individual checks.

Implementers should treat a fusion function that depends on arrival order as a defect. Formalists can later host the algebra in Lean. Architects should not require every newcomer to enjoy the word Quantale; the primer sentence is enough for a first pass.

## Tie-in to Helen and Alice

Helen’s **any** capability and Alice’s narrower grant must combine without depending on who logged in last. A restart that reloads capability objects must reach the same coverage as the live node. If Godot’s local plaque and OTP’s check disagree, the combination rule has been skipped.
