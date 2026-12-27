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

> **Concept Primer.** A measurement, a timestamp, and a position arrive with a bound. Dropping the bound invents a sharpness the evidence does not have. Uncertainty is that recorded bound. It travels with the value, under the shared mathematical standards.

Maths already requires that a recorded uncertainty does not depend on which node ran the calculation. This note is the CONCRETE place for the bound itself. Finite machines already force a decision about how to be approximate. A later reading of a sensor, a clock, or a fused position needs the same honesty: the value and the uncertainty stay together.

The programme site treats statistics, uncertainty, and probability as standards and best practices that everyday operations will need. Human intuition with those ideas is often poor, so the standard matters. Later paper is sharper: measurements stripped of physical tolerances and clock-drift error bars are incomplete. A clock stamp without its drift bound invents a precision the hardware does not have. September’s lab leaves room for confidence on a node’s position belief, and keeps that belief distinct from a labelled god-view. The lab does not yet carry a product uncertainty record.

Possibilia, Quantale, and recorded conflict sit nearby. Possibilia name the histories still compatible with the evidence. Quantale is the working name for combining those judgements. Recorded conflict stores disagreement. Uncertainty is the bound on a value. Those notes do not replace it. The sources do not yet name the exact uncertainty algebra, the exact clock-bound encoding, or the exact visualisation. Those remain open.

## Tie-in to Helen and Alice

When Alice’s node records a calculation, a time, or a position, Helen’s node must be able to read the same value and the same bound. If one node dropped the uncertainty, the circle would treat an approximation as a sharp fact. The current beat does not yet show two nodes comparing a bounded measurement. Until it does, a briefing must not treat a printed number as more certain than the evidence.
