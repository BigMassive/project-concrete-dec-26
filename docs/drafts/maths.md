---
id: maths
title: Maths
layer: programme
prerequisites: [concrete]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
stability: candidate
---

# Maths

> **Concept Primer.** CONCRETE needs shared mathematical standards so a calculation, a comparison, and a recorded uncertainty do not depend on which node ran them. Finite machines cannot hold every real number. The standard is the agreed way to be precise, and the agreed way to be approximate.

The programme site treats maths standards as foundational. Integer arithmetic can agree everywhere. Decimal and real values cannot: a finite binary representation leaves gaps, and every fill of a gap is a decision. In a distributed system those decisions must be shared. Otherwise understandability and predictability fail, because two honest nodes can print two answers.

Later paper adds a second demand. A measurement, a timestamp, and a position arrive with a bound. Dropping the bound invents a sharpness the evidence does not have. The mathematical foundation therefore covers both the value and the uncertainty that travels with it.

Computing pre-history already records that binary floating point is a decision about how to be approximate. This note is the CONCRETE place for the shared standard that follows from that fact. The sources do not yet name the exact numeric formats, the exact uncertainty algebra, or the exact clock-bound encoding. Those remain open.

## Tie-in to Helen and Alice

When Alice authors an information object, the bytes under the ContentHead must mean the same thing on Helen’s node and on a later restart. If a plaque, a check, or a later fusion step depended on a private rounding rule, the circle would lose a common reading of the same commit.
