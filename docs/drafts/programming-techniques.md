---
id: programming-techniques
title: Programming techniques
layer: programme
prerequisites: [concrete, maths]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
stability: candidate
---

# Programming techniques

> **Concept Primer.** Software for a distributed and decentralised foundation is not the same job as software for one machine and one owner. CONCRETE needs programming techniques and best practices that keep names, grants, uncertainty, and provenance intact.

Developers work on the foundation and on tools that sit on it. Users feel the result: whether a calculation matches on another node, whether a refusal is visible, whether a citation still names the commit that was current.

Useful habits include: treat durable names as durable; do not invent a second head in the UI; fail closed; carry uncertainty with the value; keep authority and capability apart; write for many circles, not one process.

Formal methods belong with these techniques. Live [Maths](maths.html) already says best-effort engineering is no longer good enough for risk-to-life work. The Lean 4 kernel track is one place those proofs start. It is not the whole programming practice.

The detailed style guide, the language set, and the review rules are still open. This note does not invent them.

## Tie-in to examples

A programmer walking [Helen-Alice](helen-alice.html) has to keep the DID, the ContentHead, the principal key, and the covering authority apart. Mixing those facts is how a tool starts promising a mutate the node will refuse.
