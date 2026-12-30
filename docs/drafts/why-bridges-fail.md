---
id: why-bridges-fail
title: Why bridges fail
layer: programme
prerequisites: [stovepipes]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
stability: candidate
---

# Why bridges fail

> **Concept Primer.** A bridge, or translator, is a special join between [stovepipes](stovepipes.html). It is a tempting repair. It is doomed to long-term failure. The durable path is a common foundation, not another join.

Independently built systems force each team to make its own design decisions. Those decisions become barriers. People still need to move work across the tubes. Staff copy and re-key. Teams add point-to-point bridges. Integrators offer translators. A join can make one pair of systems talk for a while. The underlying systems stay independently built.

```mermaid
flowchart LR
  a[Stovepipe A]
  join[Bridge or translator]
  b[Stovepipe B]
  a --- join --- b
```

A bridge joins two independently built systems. The join is a special path. It does not give the two systems a common foundation.

## Why the join does not last

Each stovepipe keeps its own names, formats, security walls, and habits. A bridge has to guess, freeze, or continually chase those differences. When either side changes, the join breaks or silently mistranslates. A third system needs another join. The number of joins grows faster than the number of systems. The bridges themselves become a new estate to maintain, secure, and explain.

Users then have to understand not only the tools, but the translators between them. That works against understandability and predictability. Hidden joins are also a way for one user’s actions to affect someone else without a clear account of why.

Security boundaries remain important. A join that ignores them is not the repair either. The stovepipe problem is that mismatched walls often block sharing that the parties already want. Extra joins around those walls leave the walls in place.

## The path that does last

Users need a single ecosystem that technically minimises barriers to efficiency, cooperation, and teamwork. That ecosystem comes from a common [socio-technical](socio-technical.html) foundation. Barriers can still exist. They should come from human choice, need, trust, and sometimes law.

This note names why bridges fail. It does not invent a catalogue of every historical translator.

## Tie-in to examples

[Manufacturing](manufacturing.html) already names current stovepipes between design, live manufacturing capability, backlogs, logistics, and stock. A ventilator workflow that depended on a translator between each organisation would keep those tubes in place.

[North Sea Drift](north-sea-drift.html) already has four organisations that have never integrated their systems. A bridge between each pair would still leave four independently built stacks.
