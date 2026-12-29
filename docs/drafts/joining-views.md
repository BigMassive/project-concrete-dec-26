---
id: joining-views
title: Joining overlapping views
layer: conceptual
prerequisites: [quantale, scoped-close]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
stability: candidate
---

# Joining overlapping views

> **Concept Primer.** Two parties may join their local views only where those views overlap. If the overlapping pieces agree, the join can proceed. If they contradict, the conflict is kept on that overlap. The rest of each view can still stand.

The consulted papers describe this as gluing local maps. The useful idea is ordinary: each party holds a scoped close over a space-time piece. Comparison happens on the shared piece. A public combination rule decides the join. Arrival order is not that rule.

A failed join is information. The overlap can be marked as conflicted while other pieces remain usable. A party may also coarsen what it shares, widening a bound so the shared statement stays true without revealing a sharper local fact. The sources name that duty. They do not yet settle the join algorithm, the conflict certificate, or the coarsening rule.

This note does not adopt a brand name for the join. Sheaf, topos, and similar names from the consulted papers stay in the papers until the author chooses a CONCRETE spelling.

## Tie-in to Helen and Alice

Helen’s D1 lists Alice. The restarted node’s walk does not find Alice’s key. Those are two local views of one circle. They overlap on “is Alice a member who can log in?” The honest join keeps the conflict. It does not erase D1, and it does not invent a successful login.
