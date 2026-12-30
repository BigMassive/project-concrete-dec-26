---
id: alpha-beta-omega
title: Alpha, beta, omega
layer: names
prerequisites: [distributed-identity, uncertainty]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
stability: candidate
---

# Alpha, beta, omega

> **Concept Primer.** **Alpha, beta, omega** are variable names. They stand for values in a more general mathematical approach that uses [Quantale](quantale.html) for security. Identity is one place those variables appear. The same habit will be used more widely in CONCRETE. Distributed security models can show how quantales and maths are used in practice.

The letters are not a special identity theory. They are placeholders, like \(x\), \(y\), and \(z\) in ordinary algebra. A model may bind alpha to a match score, beta to a confidence, and omega to a weight. Another model may bind the same letters to other graded values. What matters is that the values are combined by a public rule, not by a hidden dashboard.

[Uncertainty](uncertainty.html) already asks for a common mathematical framework for uncertainty, and points at quantales. [Maths](maths.html) already asks for shared standards so a calculation does not depend on which node ran it. This note is one worked use of that approach: graded security evidence, named with ordinary variables, fused by a Quantale.

## One identity reading, as an example

Identity is never 100 percent sure. A PIN can be shared. A camera can be fooled. A person can be present and still not be the [principal](principal.html). [Distributed identity](distributed-identity.html) grades the evidence that the seated person controls the key.

In that example, a model might use:

- **alpha** for how well a reading fits the claimed person
- **beta** for how much to trust that reading
- **omega** for how much that source should count beside other sources

Those bindings are illustrative. They are not a frozen identity schema. A later distributed-security model may use the same letters for a track, a clock bound, a grant coverage, or another graded fact.

## Why Quantale is the combination rule

Several readings have to be combined. A camera, a dongle, a PIN, and a track are not one number. A combination rule that depends on which sensor spoke last is a defect. [Quantale](quantale.html) is the working name for an ordered combination: associative, respectful of order, independent of which party spoke first.

Alpha, beta, and omega are inputs to that combination. Stronger evidence stays stronger. A weak reading does not silently upgrade a grant. Two honest nodes that hold the same readings should reach the same combined value.

[Distributed security](distributed-security.html) already says many mechanisms work together. The distributed security models CONCRETE makes will be able to show how quantales and maths are used in practice: which variables a model publishes, how they combine, and how an [authority](authority.html) waits on the result.

## Thresholds on a grant

Helen may say: Alice may run this workspace only when the combined grade is high enough. If a camera has already met that threshold, a separate login task may be unnecessary. If the grade is too low, the grant waits. The threshold belongs on the authority. The evidence belongs to the model that produced the variables.

The current lab uses a login stub that passes Alice’s granted workspaces. That stub is not the product grade.

## What this note does not settle

The numeric scales, the sensor set, the exact Quantale operations, and the later distributed-security models are still open. This note does not invent them. It records that alpha, beta, and omega are variable names for that wider mathematical approach.

## Tie-in to running examples

In [Helen and Alice](helen-alice.html), Alice logs in with the console secret. That is one reading. The current example does not yet combine named variables from several sources.

[North Sea Drift](north-sea-drift.html) already fuses uncertain measurements. The same habit applies: keep the bounds, combine them lawfully, do not invent certainty. The party names Alpha and Beta in that scene are people and nodes. They are not these variables.
