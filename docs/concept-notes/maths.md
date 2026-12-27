---
id: maths
title: Maths
layer: programme
prerequisites: [concrete]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
stability: core
---

# Maths

> **Concept Primer.** CONCRETE needs the strongest possible foundation.  Maths is probably the most foundational element of CONCRETE.  We need to be able to prove properties of systems, and to be completely clear in our calculations. CONCRETE needs shared mathematical standards so a calculation, a comparison, and a recorded uncertainty do not depend on which node ran them. Finite machines cannot hold every real number. The standard is the agreed way to be precise, and the agreed way to be approximate.

Computing has for decades been about making useful tools.  Unfortunately, best-effort engineering is no longer good enough.  We need proven capabilities, whether that's to defend against a cyber attack, provably keep secrets secret, to keep AI algorithms in check, or whatever.  Algorithms, data, and computations can be risk-to-life operations, and if not, can certainly affect lives - we owe this to ourselves (otherwise we'll be working on foundations of sand).

Pure mathematics is often highly abstract.  While CONCRETE needs to be able to enable mathematicians of the future, it also needs to be able to support real-world activities.  No system can fully mathematically model the entire universe in which it resides - it will always be an approximation.  CONCRETE recognises this.  Amongst other implications, this means that we won't be able to 'prove CONCRETE', CONCRETE will always represent an engineering standards approach.  

For early prototype development CONCRETE adopts the use of lean4.  Maybe in the long-term this will be superseded, but for now this is considered good enough.

## Tie-in to Helen and Alice

Almost everything derives from the mathematical base.  When Alice carries out a calculation on one node, the same calculation must generate the same result on any other node.  When Helen authorises Alice to do something, we want to be able to prove that Alice gains that authority and nothing else.
